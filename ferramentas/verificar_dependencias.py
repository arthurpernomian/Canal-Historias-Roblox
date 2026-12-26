"""Confere se a máquina tem tudo o que os programas da bíblia padrão precisam (achado R25). Criado em 26/12/2026.

Achado R25 (grave): "o pacote não reproduz o processo inteiro em instalação limpa". Teste de aceite: "executar a partir de
outra pasta em instalação limpa e registrar falhas por módulo antes de medir". Este programa:
1. confere os módulos Python (obrigatórios e opcionais) e o ffmpeg/ffprobe;
2. importa cada programa da bíblia a partir de uma pasta temporária (outra cwd, em subprocesso com `python3 -I`), para provar
   que nenhum depende do caminho de onde foi chamado. Programas sem `if __name__ == '__main__'` que fazem trabalho no nível
   de cima (rodariam ao importar) não são executados: o programa confere a sintaxe e importa só as dependências deles, e marca "sem guarda";
3. imprime uma tabela ok/falta e sai com código 1 se faltar algo obrigatório (opcional faltando só avisa).

Uso:
    python3 -I ferramentas/verificar_dependencias.py [--json SAIDA.json]
"""
import argparse
import ast
import json
import os
import shutil
import subprocess
import sys
import tempfile

PASTA = os.path.dirname(os.path.abspath(__file__))

# (módulo, obrigatório, para quê)
MODULOS = [
    ('cv2', True, 'quadro_a_quadro (vídeo frame a frame)'),
    ('numpy', True, 'quase todos'),
    ('pandas', True, 'resumo_referencias'),
    ('scipy', True, 'mixar_som'),
    ('pyloudnorm', True, 'mixar_som (LUFS)'),
    ('soundfile', True, 'audio_faixas'),
    ('faster_whisper', False, 'transcrever_local (transcrição sem créditos)'),
    ('demucs', False, 'separar voz e fundo das referências'),
]
EXECUTAVEIS = [('ffmpeg', True), ('ffprobe', True)]
PROGRAMAS = ['quadro_a_quadro', 'medir_movimento', 'medir_cores', 'audio_faixas', 'transcrever_local', 'folhas_planos',
             'medir_voz', 'roteiro_medir', 'conferir_acoes', 'resumo_referencias', 'mixar_som', 'desempenho_youtube',
             'biblia_comum', 'avaliacao_humana', 'manifesto', 'linha_do_tempo']
# programas que dependem de um módulo opcional: a falta do módulo deixa o programa opcional também
PROGRAMA_OPCIONAL_SE_FALTAR = {'transcrever_local': 'faster_whisper'}


def rodar_python(codigo, cwd, timeout=120):
    r = subprocess.run([sys.executable, '-I', '-c', codigo], cwd=cwd, capture_output=True, text=True, timeout=timeout,
                       stdin=subprocess.DEVNULL)
    erro = (r.stderr.strip().splitlines() or [''])[-1]
    return r.returncode == 0, erro


def conferir_modulo(nome, cwd):
    return rodar_python(f'import {nome}', cwd)


def tem_guarda_main(arvore):
    for no in arvore.body:
        if isinstance(no, ast.If):
            t = ast.unparse(no.test)
            if '__name__' in t and '__main__' in t:
                return True
    return False


def so_definicoes(arvore):
    """Biblioteca: no nível de cima só imports, funções, classes, constantes e textos (importar não roda nada)."""
    seguros = (ast.Import, ast.ImportFrom, ast.FunctionDef, ast.ClassDef, ast.Assign, ast.AnnAssign)
    for no in arvore.body:
        if isinstance(no, seguros):
            continue
        if isinstance(no, ast.Expr) and isinstance(no.value, ast.Constant):
            continue
        if isinstance(no, ast.Expr) and ast.unparse(no).startswith('sys.path.insert('):
            continue
        return False
    return True


def imports_do_topo(arvore):
    """Só as linhas de import do nível de cima (sem executar o resto do programa)."""
    return [ast.unparse(no) for no in arvore.body if isinstance(no, (ast.Import, ast.ImportFrom))]


def conferir_programa(nome, cwd, pasta=PASTA):
    """(ok, observação). Importa a partir de `cwd` (outra pasta), com a pasta dos programas no sys.path."""
    caminho = os.path.join(pasta, nome + '.py')
    if not os.path.isfile(caminho):
        return False, 'arquivo não existe'
    try:
        arvore = ast.parse(open(caminho, encoding='utf-8').read(), caminho)
    except SyntaxError as e:
        return False, f'erro de sintaxe: {e}'
    prefixo = f'import sys; sys.path.insert(0, {pasta!r}); sys.argv = [{caminho!r}]\n'
    if tem_guarda_main(arvore) or so_definicoes(arvore):
        ok, erro = rodar_python(prefixo + f'import {nome}', cwd)
        return ok, '' if ok else erro
    ok, erro = rodar_python(prefixo + '\n'.join(imports_do_topo(arvore)), cwd)
    return ok, 'sem guarda __main__: conferidos só os imports' + ('' if ok else f'; {erro}')


def verificar(pasta=PASTA, programas=PROGRAMAS):
    linhas = []
    with tempfile.TemporaryDirectory(prefix='dep-') as cwd:
        faltando_mod = set()
        for nome, obrig, uso in MODULOS:
            ok, erro = conferir_modulo(nome, cwd)
            if not ok:
                faltando_mod.add(nome)
            linhas.append({'tipo': 'módulo', 'nome': nome, 'obrigatorio': obrig, 'ok': ok, 'obs': uso if ok else erro})
        for nome, obrig in EXECUTAVEIS:
            cam = shutil.which(nome)
            linhas.append({'tipo': 'programa externo', 'nome': nome, 'obrigatorio': obrig, 'ok': bool(cam),
                           'obs': cam or 'não está no PATH'})
        for nome in programas:
            ok, obs = conferir_programa(nome, cwd, pasta)
            dep = PROGRAMA_OPCIONAL_SE_FALTAR.get(nome)
            obrig = not (dep and dep in faltando_mod)
            linhas.append({'tipo': 'ferramenta', 'nome': nome, 'obrigatorio': obrig, 'ok': ok, 'obs': obs,
                           'cwd': 'pasta temporária'})
    falta_obrig = [l['nome'] for l in linhas if l['obrigatorio'] and not l['ok']]
    return linhas, falta_obrig


def main(argv=None):
    ap = argparse.ArgumentParser(description='Confere as dependências da bíblia padrão (R25)')
    ap.add_argument('--json')
    a = ap.parse_args(argv)
    linhas, falta = verificar()
    print(f'{"tipo":<17} {"nome":<20} {"situação":<8} {"":<11} observação')
    for l in linhas:
        sit = 'ok' if l['ok'] else 'FALTA'
        print(f"{l['tipo']:<17} {l['nome']:<20} {sit:<8} {'obrigatório' if l['obrigatorio'] else 'opcional':<11} {l['obs']}")
    print(f'python {sys.version.split()[0]} em {sys.executable}; programas importados a partir de uma pasta temporária')
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as f:
            json.dump({'python': sys.version, 'linhas': linhas, 'faltando_obrigatorio': falta}, f, ensure_ascii=False,
                      indent=1)
    if falta:
        print('FALTA (obrigatório):', ', '.join(falta))
        return 1
    print('tudo o que é obrigatório está instalado')
    return 0


if __name__ == '__main__':
    sys.exit(main())
