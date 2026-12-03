# Testes do roteiro_medir.py. Rode com: python3 -I -m pytest -q ferramentas/test_roteiro_medir.py
from roteiro_medir import (avisos, avisos_do_bloco, efeitos, frases, ler_linhas, onde, palavras,
                           palavras_entre_aspas, pausa, preencher, resumo,
                           tempos, trechos_iguais)

EXEMPLO = """## Parte 1 · 0:00–4:30

### 0:00 · Gancho

| Tempo | Narração | Imagem | Som |
|---|---|---|---|
|  | Nesta cidade, quem tira zero vira zumbi. | O meteoro | música: tensa |
|  | A diretora gritou: “Dez.” | A diretora | efeito: tique-taque; efeito: tambor |
|  | “Nove.” | “9” no telão | pausa 1,5 s |
|  | E eu pensei: "fui eu." | Close | música para 2 s |

| Parte | Tempo |
|---|---|
| 1 | 0:00 |
"""


def test_palavras():
    assert palavras("Nesta cidade, quem tira zero vira zumbi.") == 7
    assert palavras("— ... uuuh") == 1


def test_palavras_entre_aspas():
    assert palavras_entre_aspas('A diretora gritou: “Dez. Nove.” E "fui eu".') == 4


def test_frases():
    assert frases("Dez. Nove! Oito? E…") == 4
    assert frases("sem ponto no fim") == 1
    assert frases("") == 0


def test_frases_reticencias_nao_terminam_a_frase():
    assert frases("E ela não fazia ideia... ...fui eu.") == 1
    assert frases("“Uuuh... isso… é... ouro.”") == 1


def test_resumo_conta_frases_no_bloco_inteiro():
    texto = """### Bloco

| Tempo | Narração | Imagem | Som |
|---|---|---|---|
|  | E naquela sexta, todos estavam assim, | A quadra | |
|  | eu inclusive. | Close | efeito: gemido |
"""
    bloco = resumo(ler_linhas(texto), 60)[("", "Bloco")]
    assert bloco["frases"] == 1
    assert bloco["pal"] == 8
    assert bloco["efeitos"] == 1
    assert bloco["linhas"] == 2


def test_efeitos_e_pausa():
    assert efeitos("efeito: tique-taque; efeito: tambor; música para 2 s") == 2
    assert pausa("pausa 1,5 s; efeito: x") == 1.5
    assert pausa("música para 2 s") == 0


def test_ler_linhas_ignora_outras_tabelas():
    linhas = ler_linhas(EXEMPLO)
    assert len(linhas) == 4
    assert linhas[0]["bloco"] == "0:00 · Gancho"
    assert linhas[0]["parte"] == "Parte 1 · 0:00–4:30"
    assert linhas[1]["som"] == "efeito: tique-taque; efeito: tambor"


def test_tempos():
    assert tempos(ler_linhas(EXEMPLO), 60) == [0, 7, 11, 13.5]


def test_preencher():
    texto = preencher(EXEMPLO, 60)
    assert "| 0:00 | Nesta cidade" in texto
    assert "| 0:11 | “Nove.”" in texto
    assert "| 0:13 | E eu pensei" in texto
    assert "| 1 | 0:00 |" in texto
    assert preencher(texto, 60) == texto
    assert texto.replace("| 0:00 | Nesta", "|  | Nesta").count("\n") == EXEMPLO.count("\n")


def test_avisos():
    assert avisos("Minha média era 1,5.")
    assert avisos("Tirei 10%.")
    assert avisos("Seis da manhã, sexto ano, cem por cento.") == []


def test_avisos_aspas_sem_par():
    assert avisos("Ela disse: “Oi.") == ["aspas sem par"]
    assert avisos('Ela disse: “Oi.” E ele: "Tchau."') == []


def test_trechos_iguais():
    deles = "Ontem eu fui ao mercado comprar pão e leite."
    assert trechos_iguais("Eu fui ao mercado comprar pão, sim.", deles) == ["eu fui ao mercado comprar pão"]
    assert trechos_iguais("Eu fui ao mercado comprar.", deles) == []


def test_onde():
    assert onde(ler_linhas(EXEMPLO), "DIRETORA", 60) == [7]
    assert onde(ler_linhas(EXEMPLO), "telão", 60) == [11]


def test_avisos_do_bloco_efeitos_por_minuto():
    # o plano.md pede de 2 a 6 efeitos por minuto em cada bloco
    assert avisos_do_bloco(dict(dur=30.0, efeitos=4)) == ['8,0 efeitos por minuto (o plano pede de 2 a 6)']
    assert avisos_do_bloco(dict(dur=60.0, efeitos=3)) == []
    assert avisos_do_bloco(dict(dur=120.0, efeitos=1)) == ['0,5 efeitos por minuto (o plano pede de 2 a 6)']
    assert avisos_do_bloco(dict(dur=20.0, efeitos=0)) == []  # bloco curto: poucos efeitos não é erro
