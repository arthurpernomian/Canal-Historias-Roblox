# Testes do cerebro_assets.py. Rode com: python3 -I -m pytest -q ferramentas/test_cerebro_assets.py
import numpy as np
from PIL import Image

from cerebro_assets import ALTURA_DA_PECA, personagem


def test_personagem_sai_sem_a_nevoa_e_cortado_no_desenho(tmp_path):
    rgba = np.zeros((400, 400, 4), np.uint8)
    rgba[..., 3] = 20                             # a névoa quase invisível que o ChatGPT deixa em volta
    rgba[100:300, 150:250] = (200, 80, 40, 252)   # o personagem, com 100 x 200 px
    Image.fromarray(rgba).save(tmp_path / 'folha.png')
    destino = personagem(str(tmp_path / 'folha.png'), 'teste', str(tmp_path))
    im = Image.open(destino)
    assert im.height == ALTURA_DA_PECA
    assert abs(im.width / im.height - 0.5) < 0.06   # cortado no desenho, não na imagem inteira
    assert np.asarray(im.convert('RGBA'))[..., 3].max() == 255   # o corpo fica opaco
