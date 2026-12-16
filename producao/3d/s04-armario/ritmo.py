"""Ajusta a história a outra gravação, palavra por palavra.

Os planos foram escritos nos segundos da narração `02-ana`. Com uma voz nova, cada tempo (troca de plano, gesto, cara, pulo, zoom) vai para
o mesmo ponto da mesma palavra na gravação nova. O texto precisa ser o mesmo; palavra a mais ou a menos é tolerada.
"""
import bisect
import copy
import difflib
import json
import re
import unicodedata


def _limpa(w):
    w = unicodedata.normalize('NFD', w.lower())
    return re.sub(r'[^a-z0-9]', '', ''.join(c for c in w if unicodedata.category(c) != 'Mn'))


class Ritmo:
    def __init__(self, antes, depois):
        a, b = (json.load(open(x, encoding='utf-8'))['palavras'] for x in (antes, depois))
        s = difflib.SequenceMatcher(None, [_limpa(p[2]) for p in a], [_limpa(p[2]) for p in b], autojunk=False)
        pares = [(0.0, 0.0)]
        for m in s.get_matching_blocks():
            for k in range(m.size):
                for j in (0, 1):
                    pares.append((a[m.a + k][j], b[m.b + k][j]))
        self.iguais = (len(pares) - 1) / 2 / len(a)
        fim = max(0.6, 0.0)
        pares.append((a[-1][1] + fim, b[-1][1] + fim))
        self.x, self.y = [0.0], [0.0]
        for p, q in pares[1:]:
            if p > self.x[-1] + 1e-3:                                # sempre para a frente, sem dois tempos iguais
                self.x.append(p)
                self.y.append(max(q, self.y[-1] + 1e-3))

    @staticmethod
    def _vai(t, x, y):
        if t <= x[0]:
            return y[0] + (t - x[0])
        if t >= x[-1]:
            return y[-1] + (t - x[-1])
        i = bisect.bisect_right(x, t) - 1
        return y[i] + (y[i + 1] - y[i]) * (t - x[i]) / (x[i + 1] - x[i])

    def novo(self, t):
        return self._vai(t, self.x, self.y)

    def velho(self, t):
        return self._vai(t, self.y, self.x)

    def plano(self, p):
        """O mesmo plano nos tempos da gravação nova."""
        n, N = dict(p), self.novo
        n['t'] = (N(p['t'][0]), N(p['t'][1]))
        n['soco'] = [(N(t), q) for t, q in p['soco']]
        n['quem'] = {}
        for nome, a in p['quem'].items():
            a = copy.copy(a)
            a['trilha'] = [(N(k[0]), *k[1:]) for k in a['trilha']]
            a['gestos'] = [(N(t), g) for t, g in a['gestos']]
            a['cara'] = [(N(t), c) for t, c in a['cara']]
            a['pulos'] = [(N(t), d, h) for t, d, h in a['pulos']]     # a duração do pulo não muda: é física
            a['olha'] = [(N(t), x, y) for t, x, y in a['olha']]
            a['fala'] = a['fala'] and (N(a['fala'][0]), N(a['fala'][1]))
            n['quem'][nome] = a
        if p['acao']:
            n['acao'] = lambda ctx, f, t, ac=p['acao']: ac(ctx, f, self.velho(t))
        return n


if __name__ == '__main__':                                           # prova: voz 20% mais rápida e com uma pausa no meio
    import os
    import sys
    import tempfile
    arq = sys.argv[1]
    d = json.load(open(arq, encoding='utf-8'))
    f = lambda t: t / 1.2 + (1.5 if t > 100 else 0)      # noqa: E731
    tmp = os.path.join(tempfile.gettempdir(), 'ritmo-prova.json')
    json.dump({'palavras': [[f(a), f(b), w] for a, b, w in d['palavras']]}, open(tmp, 'w', encoding='utf-8'))
    r, i = Ritmo(arq, arq), Ritmo(arq, tmp)
    assert r.iguais == 1 and all(abs(r.novo(t) - t) < 0.01 for t in (0.5, 12.55, 47.1, 200.0))
    assert all(abs(i.novo(p[0]) - f(p[0])) < 0.01 for p in d['palavras'][1:]) and abs(i.velho(i.novo(38.15)) - 38.15) < 1e-6
    print('ritmo: ok')
