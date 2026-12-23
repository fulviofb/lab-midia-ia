# Planos gerados por IA

Para personagens e cenas que código não desenha. Regra de ouro: **a IA anima; o resto se compõe.** O modelo de vídeo
cuida só do que precisa de movimento orgânico (personagem); cenário, props, texto, câmera e luz ficam no compositor
(HyperFrames), onde são exatos e repetíveis.

## Ordem de produção (cada passo com aprovação)

1. **Estilo travado:** paleta, traço, textura, 2–3 quadros de referência. Teste: troque o assunto da imagem; o que
   continuar verdadeiro é estilo.
2. **Fichas antes de qualquer shot:**
   - personagem: frente, 3/4, lado e costas, linha de expressões, poses de ação, chips de cor, closes de detalhe,
     comparação de altura (em cabeças), fundo branco liso;
   - cenário: plano de estabelecimento, sub-áreas rotuladas, ângulos, props-chave, luz, chips de cor.
   Personagem novo entra em **line-up ao lado dos existentes**, com 2–3 graus de estilização para escolher. Semelhança
   com pessoa real vem pelos traços (cabelo, roupa), nunca pela renderização: estilos misturados parecem mundos diferentes.
3. **Roteiro e beat sheet** (SKILL.md, seção 2).
4. **Um still por shot**, aprovado antes de animar.
5. **Movimento** (este arquivo).
6. **Som** e **montagem** no HyperFrames, com passe de cor.

## Shot Spec (um por plano)

```
SHOT: <id>   DURAÇÃO: <s>   FPS: <24>
HISTÓRIA: o que muda neste plano (expectativa → virada, se houver)
TEMPO: o que acontece em cada segundo (0–1s ..., 1–2,5s ..., 2,5–4s ...)
PERSONAGEM: ficha + pose inicial (e final, se FLF); tamanho no quadro (% da altura)
CENÁRIO: ficha + área; estado dos props (ex.: tábua lisa → uma marca → várias)
ESCALA: alturas em números (personagem vs. objetos)
PLANO:  tamanho e ângulo (geral = onde, médio = ação, close = emoção; altura do olho | baixo | alto | plongée total)
CÂMERA: <movimento>. Movement: o que a câmera faz fisicamente. Speed: ritmo. Framing: o que fica no quadro.
        End: como o plano termina (ex.: "dolly in. Movement: move forward in a straight line toward the child.
        Speed: very slow, 3% in 4s. Framing: medium shot, child centered. End: holds still on a medium close-up.")
LENTE:  focal e foco (35 mm = ambiente, 50 mm = neutro, 85 mm = rosto; foco raso | profundo; rack focus A → B)
LUZ:    fonte motivada, direção e qualidade (ex.: janela à esquerda, suave, golden hour, rim no cabelo)
COR:    grade e paleta do plano, presa ao estilo travado (ex.: natural quente; sombras azuladas suaves)
ATUAÇÃO: o processo emocional quadro a quadro, não um rótulo ("pausa, respira fundo, ombros relaxam, levanta a
         cabeça, sorriso calmo" em vez de "fica feliz")
ROTA: i2v | primeiro+último quadro | trajetória | referência; modelo; seed(s)
```

O campo End obriga a dizer onde o movimento para. Sem ele o modelo continua o movimento ou inventa um zoom.

### Vocabulário de direção

Use o nome canônico da técnica no prompt: o modelo reconhece o termo. Exceção medida no LTX local: nome de
equipamento (truck, dolly) pode virar objeto na cena; lá, descreva o efeito na imagem. Para animação pintada e narrativa calma,
comece por estes:

| Campo | Termos úteis | Evite (salvo intenção clara) |
|---|---|---|
| Movimento | static locked-off, slow push in, dolly in/out, pedestal up/down, arc left/right, slider, pan, tilt, crane up | whip pan, crash zoom, FPV drone, snorricam, handheld forte |
| Plano | extreme long, establishing, full body, medium, medium close-up, close-up, insert, over-the-shoulder, two-shot | dutch angle (só para estranhamento) |
| Ângulo | eye level (na altura da criança), low angle (personagem grande), high angle (personagem pequeno), overhead | worm's-eye extremo |
| Lente | 35 mm, 50 mm, 85 mm, shallow focus, deep focus, rack focus | fisheye, tilt-shift (vira "miniatura") |
| Luz | motivated, window light, golden hour, blue hour, soft key, rim light, backlight, dappled, high-key, candlelight | low-key duro, underlighting (assusta criança) |
| Cor | natural grade, warm amber, palette (chips do estilo travado), cool blue para a noite | teal and orange, bleach bypass, hyper-saturation |
| Atmosfera | haze, dust motes num raio de luz, mist, rain suave, snow | smoke denso, sparks |
| Tempo | slow motion leve no clímax, freeze frame, time-lapse para passagem de tempo | speed ramp, stutter, boomerang |

Para pesquisar: **melies.co/cinematic-techniques** (424 técnicas com definição, prompt e "o que costuma dar errado"),
**aicameramovements.com** (46 movimentos no formato Movement/Speed/Framing/End), **eyecannndy.com** (clipe de cada
técnica), **shot.cafe** (stills por tamanho de plano, ângulo e cor), **film-grab.com** (stills por filme, com DP e
câmera). Os stills de filmes têm direitos autorais: servem para estudar a geometria do quadro, nunca como quadro
inicial nem como referência de estilo numa peça publicada.

## Rotas de geração (ComfyUI)

| Rota | Quando | Observação |
|---|---|---|
| **Imagem-para-vídeo (i2v)** | Ação simples a partir do still aprovado | Preserva o estilo do quadro inicial |
| **Primeiro + último quadro (FLF)** | Arco emocional pose A → pose B; segurar câmera | Mesma pose nas duas pontas = gesto que volta ao lugar, sem zoom |
| **Trajetória (Motion Track)** | Gesto com caminho e tempo exatos (mão pega objeto) | Trajetórias geradas por código; trava o 1º quadro pintado |
| **Referência / ingredientes** | Animatic e previz com elementos consistentes | Tende a puxar para o estilo dos dados do LoRA (ex.: 3D); não usar no final pintado |
| **Pose por vídeo de referência** | Atuação com peso e timing reais | Filmar uma pessoa atuando e transferir para o personagem |

Modelos de referência testados: LTX 2.5 (i2v, FLF, IC-LoRAs) roda numa GPU de 8 GB em int8 (~3–6 min por clipe
de 4s); Wan 2.2 5B é a opção leve. Modelos maiores ou 1080p: nuvem. Para prompts controlados, **desligue o prompt
enhancer** dos templates.

## Regras de prompt que funcionaram

- **Personagem grande no quadro.** Fundo de chroma é pixel desperdiçado: quadro vertical com o personagem a ~85% da
  altura. Prop pequeno em baixa resolução vira outra coisa (pincel virou cartão) → enquadrar maior, subir resolução e
  descrever o objeto explicitamente, repetindo o nome.
- **Câmera:** "The camera does not move or zoom" ajuda, mas não basta. Gestos em direção à câmera provocam zoom-in →
  pedir o gesto **para o lado** ("reaches to her side… stays the same size in the frame"). Zoom teimoso: FLF com a
  mesma pose nas duas pontas e "then settles back to the starting pose".
- **Ninguém além do personagem.** Citar outra pessoa ("a friend to his left") faz o modelo desenhá-la. Escreva
  "someone off-screen to the left of the frame" + "He is the only person in the frame; nobody else appears and
  nothing enters the frame".
- **Tudo no positivo.** Com modelos destilados (cfg 1), o negative prompt é ignorado.
- **Descreva o processo da ação**, com tempos (seção Shot Spec), não o resultado.
- **Duas seeds por ação.** Cerca de 1 em 4 clipes vem com zoom ou intruso.
- FLF costuma terminar o movimento antes do fim e congelar no quadro-âncora → aparar na montagem ou pedir mais ação.

### Medido num clipe musical (27/11/2026, LTX-2.5 local, 63 clipes)

- **Primeiro + último quadro** funcionou 3 de 3, inclusive para trocar de cenário (presépio de brinquedo → estábulo).
- **Descreva a câmera pelo efeito na imagem**, sem nome de equipamento: "truck/dolly" fez aparecer um caminhão, 2 de 2.
- Funcionam: avanço, por cima do ombro, subida vertical. Falharam 4 de 4: deslocamento lateral e recuo. Para esses,
  mova o still por código.
- Frase de trava ajuda ("a estrela fica exatamente onde está"). "Appears only once" não teve efeito.
- Corte o último 0,5 s de todo clipe. Roda de crianças girando troca pessoas de lugar: evite ou use previz.

## Seedance e Kling na Magnific (consultado em 22/12/2026; muda, conferir antes)

- **Seedance 2.6 / Flash:** 4 a 30 s; referências de imagem, personagem e áudio **ou** quadro inicial/final, nunca os
  dois juntos. Com quadro inicial, ele é o quadro zero: o prompt não contradiz o que já está nele.
- **Kling 4.5 Preview:** até 45 s, só quadro inicial/final, sem referência. Rascunho barato para testar o plano.
- Prompt de vídeo descreve ação, câmera, tempo e som. **Não redescreve a aparência** que a referência já define.
- Um bloco final de exclusões curto e genérico (sem música, sem legenda, sem texto) é aceitável aqui; no LTX local não.
- Áudio de referência guia o ritmo, mas a voz é refeita: a música original entra sempre por cima, na montagem.
- Simule o custo e peça autorização antes de gerar.

## Chroma e composição

- Personagem sobre chroma liso, câmera travada; o cenário entra no compositor. Personagem que veste verde → chroma
  **magenta ou azul**.
- O modelo devolve o chroma deslocado (ex.: #00B140 vira ~RGB 0,170,60): **meça a cor real** no clipe antes de
  recortar. Recorte com `ffmpeg chromakey` + despill + erosão de 1 px no alfa.
- **Integre pela direção da luz, não pela média:** primeiro plano tem mais contraste que o fundo (perspectiva
  atmosférica). Ajuste leve de preto e saturação, aquecimento do lado do sol, gradiente sol → sombra, contorno de luz na
  borda voltada para a fonte, sombra projetada coerente e sombra de contato sob os pés.
- Crave os pés: se o modelo fizer push-in, compense escala e posição no compositor a partir de um ponto fixo.

## QA de clipe gerado

- Identidade e estilo iguais à ficha do início ao fim (cuidado com deriva de cor na pele e no cabelo).
- Fundo de chroma uniforme (desvio-padrão baixo); câmera parada de verdade.
- Nenhuma pessoa, objeto ou zoom que não foi pedido; props mantêm a forma.
- Movimento contínuo, sem saltos (diferença quadro a quadro).
- O movimento pedido é o que aconteceu, e termina como o campo End manda. Falhas típicas por técnica:
  - **push-in / dolly in:** vira zoom óptico (o fundo não ganha paralaxe) ou não para; o personagem cresce além do
    tamanho pedido.
  - **arc / orbit:** o rosto do personagem deforma ou troca de lado; o fundo gira junto com o personagem.
  - **pedestal / crane:** vira tilt (a câmera gira em vez de subir); o horizonte inclina.
  - **pan / tilt:** a velocidade varia no meio, e aparece borrão de movimento que não foi pedido.
  - **static locked-off:** zoom lento ou deriva de alguns pixels (meça num ponto fixo do cenário).
  - **rack focus:** o foco "pulsa" ou fica tudo nítido; desfoque inventado no personagem.
- Luz e cor coerentes com o Shot Spec: a direção da luz não troca de lado no meio do clipe, o tom de pele não deriva,
  a paleta continua a do estilo travado.
- Registrar modelo, workflow, seed, prompt e resultado de cada clipe: os erros viram regra no Shot Spec seguinte.

## Máquina local (GPU de 8 GB)

- Feche o navegador antes de gerar: ele disputa RAM e dobra o tempo por passo. VAE decode estoura → tiles menores.
- Lote noturno: enfileire tudo antes de sair, mantenha o sistema acordado pedindo também a tela ativa (Modern
  Standby ignora só "sistema ativo") e ponha timeout em cada chamada da CLI (pode travar sem fim).
- Modelos com acesso restrito no Hugging Face: a pessoa aceita a licença e faz login; o agente não aceita termos.
