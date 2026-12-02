# Uso: python3 -I familias.py CANAL-shorts.csv CANAL-videos-longos.csv
# Classifica os títulos por tipo de gancho (regras com palavras em inglês, feitas para os títulos do Custki) e mostra a mediana de visualizações.
import csv, re, sys, statistics as st
REGRAS = [  # ordem = prioridade
  ('versao_completa', r'\b(FULL|COMPLETE|EPISODE|MOVIE|VERSION)\b|COMPILA'),
  ('regra_do_mundo',  r'\bIn (this|This) (city|town|world|village|World|Village|Town|City)\b|^\d+ If you |Everyone here|You shrink|Nesta CIDADE|There are NO secrets|There Are VAMPIRES in This Town'),
  ('marcador_visivel', r'above (his|her|my|your)|over everyone|\bIQ\b|LEVEL|price|days everyone|how many lives|COLOR IS YOUR'),
  ('o_pior_o_mais_lento', r'worst|slowest|UGLIEST'),
  ('tempo_futuro', r'future|Tomorrow|the past|restarts|ANOTHER UNIVERSE'),
  ('crush_segredo', r'(?i)crush|girl|fan\b|only boy'),
  ('poder_desejo', r'(?i)power|potion|wish|comes true|cupid|turns everything|IQ|LIES Become'),
  ('transformacao', r'(?i)turned into|invisible|transparent|same body|zombie|vampire|demon|cat has|human'),
  ('aviso_proibicao', r"^(DON'T|DO NOT|BEWARE|WATCH OUT|NEVER|NÃO|CUIDADO|ESCONDA|I'M NOT|Be careful|SPEND|THE DANGEROUS|EVERYTHING YOU)"),
  ('preso_obrigado', r'(?i)locked|forced|hired|survived|bunker|stuck'),
]
def fam(t):
    for nome, rx in REGRAS:
        if re.search(rx, t): return nome
    return 'objeto_lugar_misterioso'
for path, rotulo in ((sys.argv[1], 'SHORTS'), (sys.argv[2], 'LONGOS')):
    R = list(csv.DictReader(open(path, encoding='utf-8')))
    g = {}
    for r in R:
        g.setdefault(fam(r['titulo']), []).append((int(r['visualizacoes'] or 0), r['titulo']))
    print('=====', rotulo, len(R))
    for k, v in sorted(g.items(), key=lambda kv: -st.median([x for x, _ in kv[1]])):
        v.sort(reverse=True)
        print(f"{k:24} n={len(v):3}  mediana={int(st.median([x for x,_ in v]))//1000:>6}k  maior={v[0][0]//1000}k | " + ' / '.join(t[:45] for _, t in v[:3]))
    if rotulo == 'SHORTS':
        for k in ('objeto_lugar_misterioso', 'aviso_proibicao'):
            print('  --', k, ':', ' | '.join(t[:40] for _, t in sorted(g.get(k, []), reverse=True)))
