# Blender por código (3D fofinho, narração pronta)

Para personagem 3D com pelo, luz de cinema e custo zero em créditos. Aprendido num episódio
infantil narrado (dez/2026: 165,5 s, 3.972 quadros, 13 cenas). Direção, som e portões continuam no `SKILL.md`.

**Ponto de partida:** `assets/blender/cena_base.py`, uma cena mínima que já roda, com dois planos, pulo, luz e render que
para e continua. Copie para o projeto e troque o personagem.

Quando a peça crescer, separe em arquivos: `elenco.py` (materiais, personagens, atuação, luz e render), um arquivo por
cenário e `cenaXX.py` (monta a cena, define `pose` e a lista de planos). **Uma** base comum: copiar a configuração de
render para dentro de uma cena faz a correção valer num lugar e faltar no outro. Não mexer na base de um filme já
entregue: ela é o que permite refazê-lo.

## Máquina e tempo (RTX 4060 Laptop, 8 GB, Blender 5.2)

- Cycles com OptiX, ruído limpo por OpenImageDenoise na GPU, `use_persistent_data`, `adaptive_threshold = .04`.
- Final aprovado: **1280×720, 20 amostras**, cerca de 4,2 s por quadro, 2 cenas em paralelo, perto de 4 h para 165 s.
  Antes de subir amostras, comparar dois quadros lado a lado: acima de 20 não se viu diferença.
- Medir sempre 3 quadros da cena **mais pesada** e multiplicar, antes de prometer prazo.
- Render longo roda em segundo plano, sem ComfyUI ou outro uso pesado da placa ao mesmo tempo.
- `view_transform = 'Khronos PBR Neutral'` mantém as cores vivas do desenho.

## Etapas (não pular)

1. **Som primeiro.** A narração define os tempos; a tabela de planos usa segundos do vídeo final.
2. **Elenco:** uma folha com cada personagem de frente, meio de lado, de lado, triste e de costas. Aprovar antes das cenas.
3. **Quadros-chave:** o modo `meioN` rende N quadros espalhados em cada plano. Juntar numa folha só e olhar
   uma vez, em vez de abrir dezenas de imagens.
4. **Rascunho inteiro** em baixa resolução, com som. Revisar a história e passar a folha de cortes.
5. **Revisor separado** no rascunho. Neste episódio ele achou 15 pontos que a autoria não viu.
6. **Final**, conferência automática e vídeo assistido inteiro.

```bash
S=~/.claude/skills/direcao-de-video/scripts      # blender no PATH, ou o caminho completo
blender -b --factory-startup --python-exit-code 1 -P cena01.py -- PASTA 640 8 meio2
python "$S/montar_quadros.py" PASTA --folha folha.jpg
```

## Render que para e continua

Quadro pronto é pulado, então uma queda não custa a noite. Em troca, exige três cuidados:

- **`--python-exit-code 1` antes de `-P`.** Sem ele o Blender termina "com sucesso" mesmo com erro no Python.
- **Mudou a cena, saem os quadros dela.** Parar o processo, mover os quadros antigos da faixa para outra pasta e
  recomeçar. Um quadro velho (1368) sobrou assim e piscou num corte.
- **Pasta separada por resolução e versão.** Rascunho e final nunca na mesma pasta.

```bash
export O=quadros_final W=1280 A=20; mkdir -p "$O"
printf '%s\n' cena01 cena02 cena03 | xargs -P 2 -I{} bash -c \
  'blender -b --factory-startup --python-exit-code 1 -P {}.py -- "$O" $W $A tudo > "$O/{}.log" 2>&1 || { echo "FALHOU {}"; exit 1; }' \
&& python "$S/montar_quadros.py" "$O" som_original.m4a final.mp4 --fonte cena02.py:261-491
```

`montar_quadros.py` só monta se a conta fechar: nenhum quadro faltando, sobrando, cortado ou de outro tamanho, e
duração igual à do som. **Não usar `-shortest`:** ele esconde quadro faltando cortando o final do filme.
Exportar com `saida.mp4` novo; a versão entregue só é trocada depois de assistida.

## Atuação e câmera

- `pose(t)` depende só do tempo. Sorteio com semente fixa. Assim qualquer quadro pode ser refeito sozinho.
- Cada chave grava **no quadro certo** (`frame=f`). Sem isso, a animação inteira cai num quadro só.
- No corte, o personagem assume a pose nova de uma vez; desligar o borrão de movimento nos quadros vizinhos.
- Antecipação antes do pulo ou espirro, e assentamento depois. Escalonar o trio em cerca de 0,3 s: nunca em uníssono.
- Câmera começa e termina suave, com aproximação pequena. Conferir cabeças dentro do quadro no início **e** no fim.
- Foco no rosto de quem age; em plano com vários personagens, fechar menos o fundo.
- Variar aberto, médio e close.

## Boneco, pelo e luz

- Pelo = fios plantados na malha, com a cor da pele por baixo. Sem fios sobre olhos e boca, e mais curtos em volta.
- Pelo de chão e morro só perto da câmera; longe, malha lisa.
- Personagens iguais recebem um traço próprio (folha, objeto, jeito).
- Luz: principal quente na frente, preenchimento fraco do outro lado, contraluz forte atrás para acender o pelo.
- Luz de área aparece como quadrado na água e no olho: tirar do reflexo (`visible_glossy = False`).
- **Boneco de pessoa real:** pedir fotos de frente, de lado e de corpo inteiro antes de modelar; não inventar pela
  descrição. Fica estilizado, nunca retrato. Foto de criança não sai do computador nem entra em serviço externo.

## Erros que já aconteceram (checklist do revisor)

- [ ] Objeto de mão sempre na mão: copo e colher não flutuam.
- [ ] Quem bebe ou come leva até a **boca**; quem entra pelo nariz entra pelo **nariz**, não pelo olho.
- [ ] A ação que a narração diz acontece na tela (entrar no túnel, beber, encher o rio).
- [ ] Mudança grande é gradual: rio não seca nem enche num estalo.
- [ ] Mesma quantidade de personagens em planos seguidos.
- [ ] Nada flutuando ou atravessando: flor no chão, capa sem vão no pulo, água fora do barco.
- [ ] Olho fechado tem linha de cílios; rosto não fica vazio.
- [ ] Respingo é gota pequena em coroa, não miçanga.
- [ ] Nenhum pisco: comparar os saltos entre quadros com a lista de cortes planejados.
- [ ] Som idêntico ao original quando a narração já estava aprovada.
