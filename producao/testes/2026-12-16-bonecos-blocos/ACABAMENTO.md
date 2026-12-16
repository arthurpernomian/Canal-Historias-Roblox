# O que uma animação profissional tem e a amadora não tem

Pergunta do usuário (16/12/2026): "O que uma animação profissional tem de parte visual (texturas, luz, sombra, profundidade...) que uma
animação amadora não tem? adicione essas caracteristicas no nosso projeto".

A lista é conhecimento geral de produção 3D, não uma medição das referências. Tudo fica em `acabamento.py` e `texturas.py`, ligado em `cena_viva.py`;
`--simples` desliga para comparar.

| Ponto | Amadora | Profissional | No nosso projeto |
|---|---|---|---|
| Material | Cor chapada, tudo parece plástico | Cada coisa tem seu material, com brilho que varia, marcas de uso e relevo | 42 materiais: bloco pintado, forro, piso encerado e gasto, madeira com veio, chapa, lona, papelão, metal; bolas com gomos e costura |
| Luz | Uma luz de frente, tudo igual | Principal de lado, preenchimento fraco e contraluz que recorta o personagem | Três luzes seguem o assunto em todos os planos |
| Cor da luz | Branca | Quente contra fria, com motivo na história | Principal quente e contraluz fria; no apagão, azul com recorte vermelho do alarme |
| Sombra | Dura ou ausente; objeto "flutua" | Macia, com contato, e luz que rebate do chão | Sombra macia da principal, rebatida do piso no teto, oclusão mais ampla |
| Profundidade | Tudo em foco, fundo vazio | Frente, meio e fundo; foco na pessoa; ar com poeira | Foco no rosto, poeira flutuando, objetos na frente e atrás |
| Cenário | Vazio e limpo | Objetos que contam onde estamos | Bambolês, cordas, caixas, troféu, cartazes sem texto, extintor, lixeira |
| Pele e olhos | Opacos | A luz entra na pele; o olho brilha | Luz na pele do rosto; olhos e dentes mais brilhantes que a pele |
| Movimento | Para e anda de uma vez | Antecipa, passa do ponto e volta; cabelo acompanha | Mola no corpo, rosto quadro a quadro, cabelo comprido que segue o corpo |
| Câmera e lente | Parada, na altura do olho | Ângulo com intenção, borrão, lente de verdade | 19 planos, borrão de movimento, dispersão leve nas bordas, vinheta |
| Cor final | Como saiu | Tratada para dar clima | Sombras frias, luzes quentes e um pouco de contraste |

Ainda falta (próximos passos possíveis): cabelo com balanço próprio, roupa com dobra que muda no movimento, luz em faixas passando pela
grade da lâmpada e som ambiente por lugar.
