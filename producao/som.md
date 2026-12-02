# Música e efeitos sonoros

Situação em 02/12/2026: a separação com o Demucs está em andamento.

Decisões do usuário (02/12/2026): usar o Demucs, com o endereço do modelo
liberado na rede do ambiente, e não gastar créditos da ElevenLabs com o
isolador de voz.

## O que já deu para medir

Script: `ferramentas/fundo_sonoro.py`. Ele mede o som nas pausas curtas entre
as palavras.

| | Custki | MSA |
|---|---|---|
| Pausas medidas | 88 em 28 min | 605 em 19 min |
| Volume da voz | −16,5 dBFS | −19,4 dBFS |
| Som de fundo nas pausas | −22,9 dBFS (cerca de 6 dB abaixo da voz) | −29,8 dBFS (cerca de 10 dB abaixo da voz) |
| Pausas com som de fundo | 100% | 99% |
| Tipo de som | inconclusivo | parece música (a transcrição marcou "soft piano music") |

Conclusão: nos dois vídeos sempre há algo tocando por baixo da voz. No Custki,
a voz quase não deixa pausas, então não dá para ouvir o fundo sozinho. Para
entender a música e os efeitos, é preciso separar a voz do resto do áudio.

## O que falta

1. **Separar a voz do resto do áudio.** Dois caminhos:
   - **Programa gratuito (Demucs), instalado aqui. Escolhido pelo usuário.**
     Não gasta créditos e separa a voz, a música e os efeitos em faixas
     diferentes. A instalação ocupa cerca de 6 GB, e ele é lento, de 15
     minutos a 1 hora por vídeo [chute]. O endereço de onde ele baixa o modelo
     (`dl.fbaipublicfiles.com`) foi liberado na rede do ambiente em
     02/12/2026, com a aprovação do usuário. Como usar:
     `ferramentas/LEIAME.md`.
   - **Isolador de voz da ElevenLabs. Descartado pelo usuário.** Rápido, mas
     custa cerca de 1.000 créditos por minuto de áudio [a confirmar]. Os dois
     vídeos (47 min) gastariam cerca de 47 mil dos 65 mil créditos que restam
     no ciclo, e esses créditos vão fazer falta na narração. Além disso, ele
     devolve só a voz: para ter a música e os efeitos, eu teria que tirar a voz
     do áudio original por subtração, o que costuma deixar restos [deduzido].
2. **Medir o que sobrou:** quando a música entra, para e troca; o volume dela
   em relação à voz; o andamento (batidas por minuto); quantos efeitos por
   minuto e em que momentos (piadas, sustos, viradas); o tipo de cada efeito
   (pelo formato do som).
3. **Ajuda do usuário (opcional, uns 5 minutos):** ouvir 2 ou 3 minutos do vídeo
   do Custki e contar o que ouviu. Por exemplo: "música animada o tempo todo",
   "um 'boing' nas piadas", "um 'whoosh' quando muda de cena". Isso confirma o
   que as medições mostrarem.

O que eu não consigo: ouvir como uma pessoa. Consigo medir volume, ritmo e
formato do som, mas a sensação ("música fofa", "música de suspense") é dedução,
e não reconheço qual música exata é.

## Para os nossos vídeos

Música e efeitos não podem ser copiados dos canais de referência. Opções com
licença: gerar efeitos e músicas na ElevenLabs ou no OpenArt (as duas
plataformas têm essas ferramentas) ou usar a Biblioteca de Áudio do YouTube,
que é gratuita.
