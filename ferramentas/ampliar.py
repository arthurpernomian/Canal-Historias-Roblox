"""Amplia uma imagem com mais nitidez (Real-ESRGAN, modelo de desenho "anime 6B"), no computador da nuvem, sem custo.

Serve para as folhas de personagem e os cenários que ficam moles quando crescem na tela (Shorts em pé).
O fundo transparente continua transparente. O original não é alterado: a saída é outro arquivo.

Precisa (não vem no ambiente; instale na sessão):
  pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu && pip install spandrel
  o modelo: https://github.com/xinntao/Real-ESRGAN/releases/download/v0.2.2.4/RealESRGAN_x4plus_anime_6B.pth (licença BSD-3)

Uso:
  python3 ferramentas/ampliar.py MODELO.pth ENTRADA.png SAIDA.png [--vezes 2]
(sem o -I: o torch é instalado na pasta do usuário.)
"""
import argparse

import numpy as np
from PIL import Image


def preencher_transparente(rgb, alfa):
    """Põe nas áreas transparentes a cor do ponto opaco mais perto, para a borda não escurecer ao ampliar."""
    from scipy import ndimage
    opaco = alfa > 127
    if opaco.all() or not opaco.any():
        return rgb
    idx = ndimage.distance_transform_edt(~opaco, return_distances=False, return_indices=True)
    return rgb[idx[0], idx[1]]


def ampliar_rgb(modelo, rgb, lado=384, sobra=16):
    """rgb uint8 (A, L, 3) -> uint8 4x maior, em ladrilhos (pouca memória)."""
    import torch
    a, l = rgb.shape[:2]
    e = modelo.scale
    saida = np.zeros((a * e, l * e, 3), dtype=np.uint8)
    with torch.no_grad():
        for y in range(0, a, lado):
            for x in range(0, l, lado):
                y0, x0 = max(y - sobra, 0), max(x - sobra, 0)
                y1, x1 = min(y + lado + sobra, a), min(x + lado + sobra, l)
                t = torch.from_numpy(rgb[y0:y1, x0:x1].astype(np.float32) / 255).permute(2, 0, 1)[None]
                r = modelo(t)[0].clamp(0, 1).permute(1, 2, 0).numpy()
                r = (r * 255 + 0.5).astype(np.uint8)
                cy, cx = (y - y0) * e, (x - x0) * e
                h, w = (min(y + lado, a) - y) * e, (min(x + lado, l) - x) * e
                saida[y * e:y * e + h, x * e:x * e + w] = r[cy:cy + h, cx:cx + w]
    return saida


def ampliar(caminho_modelo, entrada, saida, vezes=2):
    from spandrel import ModelLoader
    modelo = ModelLoader().load_from_file(caminho_modelo).eval()
    im = Image.open(entrada)
    tem_alfa = im.mode in ('RGBA', 'LA') or 'transparency' in im.info
    a = np.array(im.convert('RGBA'))
    rgb, alfa = a[..., :3], a[..., 3]
    if tem_alfa:
        rgb = preencher_transparente(rgb, alfa)
    grande = Image.fromarray(ampliar_rgb(modelo, np.ascontiguousarray(rgb)))
    if tem_alfa:
        # a transparência cresce pelo Lanczos (rápido) e ganha contraste, para a borda ficar firme
        alfa_g = np.asarray(Image.fromarray(alfa).resize(grande.size, Image.LANCZOS), dtype=np.float32)
        grande.putalpha(Image.fromarray(np.clip((alfa_g - 64) * 2, 0, 255).astype(np.uint8)))
    destino = (im.width * vezes, im.height * vezes)
    if grande.size != destino:
        grande = grande.resize(destino, Image.LANCZOS)
    grande.save(saida)
    return grande.size


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('modelo')
    p.add_argument('entrada')
    p.add_argument('saida')
    p.add_argument('--vezes', type=int, default=2, help='quantas vezes maior (1 a 4; padrão 2)')
    a = p.parse_args()
    print(a.saida, ampliar(a.modelo, a.entrada, a.saida, a.vezes))
