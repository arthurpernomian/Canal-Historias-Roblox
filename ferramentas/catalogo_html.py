# Monta a biblioteca visual (biblioteca/catalogo.html): o simulador das curvas de animação, o
# vídeo dos movimentos, as peças do Kromo e as cores medidas nas referências. Tudo vai dentro do
# arquivo (menos o vídeo, que fica em biblioteca/catalogo/movimentos.mp4), para abrir direto no
# navegador. Refaça quando mudar uma curva, uma peça ou entrar uma referência nova.
#
# Uso: python3 -I ferramentas/catalogo_html.py [--pecas PASTA_DAS_PECAS] [--saida ARQUIVO]
# Sem --pecas, as peças do Kromo são geradas com ferramentas/avatar_pecas.py.
import argparse
import base64
import glob
import io
import json
import os
import re
import subprocess
import sys
import tempfile

from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
from movimento import CURVAS, VARIAS_CHAVES, bezier, curva  # noqa: E402

AMOSTRAS = 121


def curvas_amostradas():
    nomes = list(CURVAS) + list(VARIAS_CHAVES) + ['elástico']
    return {nome: [round(bezier(curva(nome), i / (AMOSTRAS - 1)), 4) for i in range(AMOSTRAS)]
            for nome in nomes}


def miniatura(arq, alt=150):
    im = Image.open(arq).convert('RGBA')
    caixa = im.getbbox()
    if caixa:
        im = im.crop(caixa)
    im = im.resize((max(1, round(im.width * alt / im.height)), alt), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'WEBP', quality=80)
    return 'data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode()


def pecas_do_kromo(pasta):
    saida = []
    for arq in sorted(glob.glob(os.path.join(pasta, '*.png'))):
        nome = os.path.splitext(os.path.basename(arq))[0]
        if nome.startswith(('expressao-', 'pose-')):
            saida.append({'nome': nome, 'img': miniatura(arq)})
    return saida


def cores_medidas():
    """As cores das referências (analises/*/movimento/cores.txt) e dos nossos testes
    (producao/testes/*/cores.txt), saídas do medir_cores.py."""
    saida = []
    arquivos = sorted(glob.glob(os.path.join(RAIZ, 'analises', '*', 'movimento', 'cores.txt')))
    arquivos += sorted(glob.glob(os.path.join(RAIZ, 'producao', 'testes', '*', 'cores.txt')))
    for arq in arquivos:
        texto = open(arq, encoding='utf-8').read()
        sat = re.search(r'saturação média ([\d.]+)', texto)
        bri = re.search(r'brilho médio ([\d.]+)', texto)
        paleta = re.findall(r'(#[0-9A-F]{6}) (\d+)%', texto)
        pasta = os.path.dirname(arq)
        nome = (os.path.basename(os.path.dirname(pasta)) if os.path.basename(pasta) == 'movimento'
                else 'nosso teste: ' + os.path.basename(pasta))
        saida.append({'video': nome,
                      'saturacao': float(sat.group(1)) if sat else None,
                      'brilho': float(bri.group(1)) if bri else None,
                      'paleta': [[c, int(p)] for c, p in paleta]})
    return saida


PAGINA = r'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Biblioteca visual</title>
<style>
:root { --fundo: #f6f5f1; --cartao: #ffffff; --texto: #1d1d1f; --suave: #5d5d66; --linha: #dedbd3;
        --cor: #2f7d32; --curva: #d9480f; }
@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) { --fundo: #15161a; --cartao: #1f2026; --texto: #ececf1; --suave: #a3a3ad;
                                    --linha: #34353d; --cor: #7bd27f; --curva: #ff8a50; } }
:root[data-theme="dark"] { --fundo: #15161a; --cartao: #1f2026; --texto: #ececf1; --suave: #a3a3ad;
                           --linha: #34353d; --cor: #7bd27f; --curva: #ff8a50; }
* { box-sizing: border-box; }
body { margin: 0; background: var(--fundo); color: var(--texto); font: 16px/1.5 system-ui, sans-serif; }
main { max-width: 1040px; margin: 0 auto; padding: 24px 16px 64px; }
h1 { font-size: 28px; margin: 0 0 4px; } h2 { font-size: 20px; margin: 40px 0 8px; }
p { color: var(--suave); margin: 4px 0 12px; }
.regra { background: var(--cartao); border: 1px solid var(--linha); border-left: 4px solid var(--cor);
         padding: 12px 16px; border-radius: 8px; color: var(--texto); }
.cartao { background: var(--cartao); border: 1px solid var(--linha); border-radius: 10px; padding: 16px; }
.simulador { display: grid; grid-template-columns: 220px 1fr; gap: 16px; }
@media (max-width: 700px) { .simulador { grid-template-columns: 1fr; } }
.lista { display: flex; flex-direction: column; gap: 4px; max-height: 420px; overflow: auto; }
.lista button { text-align: left; background: none; border: 1px solid transparent; color: var(--texto);
                padding: 6px 10px; border-radius: 6px; font: inherit; cursor: pointer; }
.lista button[aria-pressed="true"] { border-color: var(--curva); color: var(--curva); font-weight: 600; }
canvas { width: 100%; height: auto; display: block; }
.palco { position: relative; height: 70px; border-top: 1px dashed var(--linha); margin-top: 8px; }
.bola { position: absolute; top: 18px; width: 34px; height: 34px; border-radius: 8px; background: var(--curva); }
.controles { display: flex; gap: 12px; align-items: center; flex-wrap: wrap; margin-top: 8px; color: var(--suave); }
.controles button { background: var(--curva); color: #fff; border: 0; border-radius: 6px; padding: 6px 14px;
                    font: inherit; cursor: pointer; }
video { width: 100%; border-radius: 10px; background: #000; }
.grade { display: grid; grid-template-columns: repeat(auto-fill, minmax(120px, 1fr)); gap: 10px; }
.peca { background: var(--cartao); border: 1px solid var(--linha); border-radius: 8px; padding: 8px; text-align: center; }
.peca img { height: 110px; max-width: 100%; object-fit: contain; }
.peca code { display: block; font-size: 12px; color: var(--suave); word-break: break-all; }
.paleta { display: flex; height: 28px; border-radius: 6px; overflow: hidden; margin: 4px 0 2px; }
.cores { display: grid; gap: 14px; }
.legenda { font-size: 13px; color: var(--suave); }
</style>
</head>
<body>
<main>
<h1>Biblioteca visual do canal</h1>
<p>Feita a partir das medições dos vídeos de referência. Explicações e números em
<code>biblioteca/movimento.md</code> e <code>biblioteca/estilo.md</code>.</p>
<div class="regra"><strong>A regra:</strong> antes de montar qualquer cena, confira a biblioteca e siga o
estilo validado. Em dúvida, volte à referência original, nunca à nossa cópia.</div>

<h2>Simulador das curvas</h2>
<p>As curvas do Editor de Curvas que o motor usa. Escolha uma e veja o caminho (de 0 a 100%) e o movimento.</p>
<div class="cartao simulador">
  <div class="lista" id="lista"></div>
  <div>
    <canvas id="grafico" width="760" height="380"></canvas>
    <div class="palco"><div class="bola" id="bola"></div></div>
    <div class="controles">
      <button id="tocar">Tocar</button>
      <label>Duração <input id="duracao" type="range" min="0.2" max="3" step="0.1" value="1"> <span id="seg">1,0 s</span></label>
    </div>
  </div>
</div>

<h2>Os movimentos do motor</h2>
<p>Cada movimento que o <code>montar_teste.py</code> faz, com o pedaço do <code>montagem.json</code> que o produz.</p>
<video src="catalogo/movimentos.mp4" poster="catalogo/movimentos.jpg" controls preload="metadata"></video>

<h2>As peças do Kromo</h2>
<p>O nome embaixo de cada peça é o que vai em <code>"peca"</code> no <code>montagem.json</code>.</p>
<div class="grade" id="pecas"></div>

<h2>As cores medidas</h2>
<p>Saturação e brilho médios (de 0 a 1) e a paleta de cada vídeo. Alvo do canal: saturação de 0,40 ou mais.</p>
<div class="cartao cores" id="cores"></div>
</main>
<script>
const CURVAS = __CURVAS__;
const PECAS = __PECAS__;
const CORES = __CORES__;
const lista = document.getElementById('lista'), grafico = document.getElementById('grafico');
const ctx = grafico.getContext('2d'), bola = document.getElementById('bola');
let atual = Object.keys(CURVAS)[0], inicio = null;
function valor(nome, u) {
  const v = CURVAS[nome], n = v.length - 1, x = Math.min(Math.max(u, 0), 1) * n, i = Math.floor(x);
  return i >= n ? v[n] : v[i] + (v[i + 1] - v[i]) * (x - i);
}
function cor(nomeVar) { return getComputedStyle(document.documentElement).getPropertyValue(nomeVar).trim(); }
function desenhar(u) {
  const w = grafico.width, h = grafico.height, m = 40, ys = v => h - m - v * (h - 2 * m) / 1.4 - (h - 2 * m) * 0.2 / 1.4;
  ctx.clearRect(0, 0, w, h);
  ctx.strokeStyle = cor('--linha'); ctx.lineWidth = 1;
  [0, 1].forEach(v => { ctx.beginPath(); ctx.moveTo(m, ys(v)); ctx.lineTo(w - m, ys(v)); ctx.stroke(); });
  ctx.fillStyle = cor('--suave'); ctx.font = '14px system-ui';
  ctx.fillText('100%', 4, ys(1) + 5); ctx.fillText('0%', 12, ys(0) + 5);
  ctx.strokeStyle = cor('--curva'); ctx.lineWidth = 3; ctx.beginPath();
  CURVAS[atual].forEach((v, i) => { const x = m + i * (w - 2 * m) / (CURVAS[atual].length - 1);
    i ? ctx.lineTo(x, ys(v)) : ctx.moveTo(x, ys(v)); });
  ctx.stroke();
  if (u !== null) { ctx.fillStyle = cor('--curva'); ctx.beginPath();
    ctx.arc(m + u * (w - 2 * m), ys(valor(atual, u)), 7, 0, 7); ctx.fill(); }
  const largura = bola.parentElement.clientWidth - 34;
  bola.style.left = (largura * (0.1 + 0.75 * valor(atual, u === null ? 0 : u))) + 'px';
}
function quadro(t) {
  if (inicio === null) inicio = t;
  const dur = parseFloat(document.getElementById('duracao').value) * 1000, u = (t - inicio) / dur;
  desenhar(Math.min(u, 1));
  if (u < 1.35) requestAnimationFrame(quadro); else { inicio = null; }
}
Object.keys(CURVAS).forEach(nome => {
  const b = document.createElement('button'); b.textContent = nome; b.setAttribute('aria-pressed', nome === atual);
  b.onclick = () => { atual = nome; lista.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
                      desenhar(null); };
  lista.appendChild(b);
});
document.getElementById('tocar').onclick = () => { inicio = null; requestAnimationFrame(quadro); };
document.getElementById('duracao').oninput = e => {
  document.getElementById('seg').textContent = parseFloat(e.target.value).toFixed(1).replace('.', ',') + ' s'; };
desenhar(null);
const pecas = document.getElementById('pecas');
PECAS.forEach(p => { const d = document.createElement('div'); d.className = 'peca';
  d.innerHTML = '<img alt="" src="' + p.img + '"><code>' + p.nome + '</code>'; pecas.appendChild(d); });
const cores = document.getElementById('cores');
CORES.forEach(c => { const d = document.createElement('div');
  const fmt = v => v === null ? '?' : v.toFixed(2).replace('.', ',');
  d.innerHTML = '<strong>' + c.video + '</strong> <span class="legenda">saturação ' + fmt(c.saturacao) +
    ' · brilho ' + fmt(c.brilho) + '</span><div class="paleta">' +
    c.paleta.map(([h, p]) => '<span title="' + h + ' ' + p + '%" style="background:' + h + ';flex:' + p + '"></span>').join('') +
    '</div>'; cores.appendChild(d); });
</script>
</body>
</html>
'''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--pecas')
    ap.add_argument('--saida', default=os.path.join(RAIZ, 'biblioteca', 'catalogo.html'))
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        pecas = a.pecas
        if not pecas:
            pecas = os.path.join(tmp, 'pecas')
            subprocess.run([sys.executable, '-I', os.path.join(AQUI, 'avatar_pecas.py'),
                            os.path.join(RAIZ, 'producao/avatar/oficial'), pecas], check=True)
        dados = {'__CURVAS__': curvas_amostradas(), '__PECAS__': pecas_do_kromo(pecas), '__CORES__': cores_medidas()}
    html = PAGINA
    for chave, valor in dados.items():
        html = html.replace(chave, json.dumps(valor, ensure_ascii=False))
    os.makedirs(os.path.dirname(a.saida), exist_ok=True)
    open(a.saida, 'w', encoding='utf-8').write(html)
    print(f'{a.saida}: {len(dados["__CURVAS__"])} curvas, {len(dados["__PECAS__"])} peças, '
          f'{len(dados["__CORES__"])} vídeos com cores, {os.path.getsize(a.saida) // 1024} KB')


if __name__ == '__main__':
    main()
