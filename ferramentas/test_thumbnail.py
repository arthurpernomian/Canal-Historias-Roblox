import json
import os

from PIL import Image

import thumbnail


def test_contraste_branco_e_preto():
    assert round(thumbnail.contraste((255, 255, 255), (0, 0, 0))) == 21


def test_texto_fica_dentro_da_imagem_e_avisa_tamanho(tmp_path):
    Image.new('RGB', (1672, 941), (40, 40, 90)).save(tmp_path / 'base.png')
    receita = {'imagem': 'base.png', 'saida': 'out.jpg',
               'textos': [{'texto': 'CORRE!', 'fonte': 'Bangers-Regular', 'altura': 0.12, 'x': 0.99, 'y': 0.2,
                           'cor': '#FFFFFF', 'contorno': {'cor': '#000000', 'largura': 0.12}}]}
    (tmp_path / 'r.json').write_text(json.dumps(receita), encoding='utf-8')
    saida, avisos = thumbnail.montar(str(tmp_path / 'r.json'))
    img = Image.open(saida)
    assert img.size == (1280, 720)
    assert os.path.getsize(saida) < 2 * 1024 * 1024
    assert any('altura' in a for a in avisos)
    # a coluna da borda direita (fora da margem de 4%) continua com a cor do fundo
    borda = img.crop((1270, 0, 1280, 720)).resize((1, 1), Image.BOX).getpixel((0, 0))
    assert max(abs(a - b) for a, b in zip(borda, (40, 40, 90))) < 12
    assert os.path.exists(os.path.splitext(saida)[0] + '-celular.png')
