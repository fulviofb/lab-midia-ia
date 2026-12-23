# Montagem: levar o movimento e o som de um corte ao outro

Plano bonito não garante filme que flui. O problema mora no corte, e se resolve olhando **os dois lados** dele.

## Folha de cortes (obrigatória no animatic e em cada versão)

```
python <pasta da skill>/scripts/pares_de_corte.py video.mp4 cortes.jpg 6.0 11.6 17.3
python <pasta da skill>/scripts/pares_de_corte.py video.mp4 cortes.jpg --detectar     (só cortes secos)
```

Mostra o último quadro que sai ao lado do primeiro que entra. Para cada par, pergunte:

1. **O que puxa para o próximo plano?** Um motivo da tabela abaixo. Sem motivo = corte a repensar.
2. **Onde está o olho?** O ponto de interesse do quadro que entra fica perto de onde o olho estava no que sai.
   Salto de um lado ao outro da tela só de propósito.
3. **Parece erro?** Mesmo cenário com quase o mesmo enquadramento e gente em pose diferente = pulo. Mude o tamanho do
   plano **e** o ângulo, ou junte os dois num só.
4. **Continuidade:** quem está em cena e em que ordem, objetos na mão, roupa e cabelo, direção do movimento, lado da
   luz, fundo, estrela ou sol no céu.

## Motivos de corte

| Motivo | Como fazer |
|---|---|
| **Movimento** | sair e entrar na mesma direção e velocidade; cortar no meio da ação |
| **Forma** | a forma principal no mesmo lugar e tamanho dos dois lados (abraço → abraço, presépio → estábulo) |
| **Gesto** | começa num lugar e termina em outro |
| **Olhar** | alguém olha; o próximo plano mostra o quê |
| **Som na frente** | o som do próximo plano começa antes da imagem e chama o olhar |
| **Batida** | cortar um pouco antes, para a **ação** cair no tempo forte, não o corte |
| **Contraste** | cheio → vazio, alto → silêncio; no máximo um ou dois por peça |
| **Volta** | repetir um plano mais aberto, agora com informação nova |

Ação repetida se comprime: pule etapas e mantenha o mesmo objeto em vista. Uma ideia prepara a seguinte: cada
plano deixa uma pergunta ou uma falta que o próximo resolve.

## Pausa

- Pausa é decisão, com segundos marcados. Tire a pausa; se a frase ou a emoção mudou, devolva.
- Um momento quieto por peça, antes do ponto alto. Nele, a câmera e os efeitos param também.
- O último quadro segura: o número, o rosto ou a marca fica parado até assentar.

## Som no corte

- O que o som faz quando a imagem corta? Escolha: continua (ponte), chega antes, fica depois, ou para.
- Três ângulos do mesmo gesto: um som só, sem emenda, por cima dos três.
- Cortes de durações desiguais: um pulso constante por baixo dá unidade.
- Reverberação só na cauda; o ataque fica seco.
- **Teste do efeito sozinho:** mude voz e música; efeito que briga com a ação sai. Poucos efeitos, baixos.
- Em clipe de música, a música manda: efeito só onde ela abre espaço.

## Mapa de cortes (um arquivo no projeto)

```
Corte | Tempo | De → Para | Motivo | Olho sai → entra | Som | Situação (ok, ajustar, erro) | O que fazer
```

## Três passadas de revisão

1. **Sem som:** a história se entende? (o Claude faz, pela folha de cortes e por stills)
2. **De olhos fechados:** o som conta a mesma história e tem um respiro? (**o usuário faz**; o Claude não ouve)
3. **Os três pontos mais fracos:** o revisor separado lista três, com o tempo de cada um; corrija e repita. Pare
   quando os três forem gosto, não erro. Em geral 2 a 4 voltas.

Preferência que o usuário confirmar vira linha aqui embaixo, com a peça e o motivo. É assim que o gosto fica guardado.

### Gosto confirmado

- (ainda vazio)

## De onde veio

Lições resumidas por @beegnyc em 19/12/2026 (22 referências: x.com/beegnyc/status/2134363157141582132), adaptadas a um
ritmo mais calmo. Lemos os resumos do autor, **não assistimos aos tutoriais**. As quatro decisões por plano (SKILL.md,
seção 2) partem de uma ideia de @varunmahaan_.
