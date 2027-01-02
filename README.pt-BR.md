# Sprites

[English](README.md) | **Português** | [Español](README.es-ES.md)

Os bichos dos wallpapers dinâmicos do Gock, e o conversor que transforma as folhas desenhadas pelo ChatGPT nas sprite sheets que a cena usa.

| Pasta | O que tem |
|---|---|
| `drawings` | As folhas aprovadas, como o ChatGPT desenhou, com o fundo magenta. Uma pasta por bicho |
| `scripts` | Os programas que transformam as folhas nas sprite sheets finais e levam os bichos para uma cena |
| `animals` | Os bichos prontos para o Gock. Uma pasta por bicho: a imagem, com todas as poses, e o `animal.json`, que diz como ele se move, quando vem e a chance |
| `decor` | Os enfeites de data, como Halloween e Natal: `decor.png`, que o `decor.py` desenha por código, e um `feasts.json` para cada cena. Copie os dois para a pasta da cena |

As pastas precisam ficar lado a lado, com esses nomes: o conversor lê a `drawings` e escreve na `animals`.
As folhas que ainda esperam aprovação ficam na pasta `new`, ao lado delas. Ela existe só no seu PC: o git a ignora.
Uma folha usada por dois bichos fica na pasta de um deles: a `ufo-and-birds` está em `ufo`, e também faz os `birds`.

## Por que as imagens são tão pequenas

Na folha, cada quadradinho do pixel art tem de 16 a 32 pixels de lado, todos da mesma cor. A cena é uma grade de 640×360 quadradinhos, e o
Gock amplia tudo para caber na tela. Por isso a imagem só precisa de um pixel para cada quadradinho.

A raposa é um exemplo: ela tem 37 quadradinhos de largura na folha, e 37 pixels na imagem. É o mesmo desenho, sem perder nada.

Os bichos menores perdem um pouco de detalhe, porque a folha tem mais quadradinhos do que cabe no tamanho deles na cena. O conversor junta
vários em um.

## Como a folha vira imagem

1. A folha é dividida em quadrados do lado indicado na tabela, e vale a cor do meio de cada um. Magenta (`#FF00FF`) é transparente.
2. As poses são separadas, pelas colunas e linhas da tabela.
3. As poses do mesmo movimento ficam em molduras do mesmo tamanho, com o corpo no mesmo lugar, para o bicho não tremer.
4. A imagem é reduzida, se a tabela pedir. Cada quadrado novo fica com a cor que mais aparece nele, e os olhos pesam mais.
5. A sobra em volta é cortada, e todas as poses vão para um PNG transparente só, com um pixel por quadrado.

| Bicho | Folha | Lado do quadrado | Poses | Tamanho na cena e retoques |
|---|---|---|---|---|
| `birds` | `ufo-and-birds`, metade de baixo | 32 | 4×1 | inteiro |
| `ufo` | `ufo-and-birds`, metade de cima | 32 | 1 | inteiro; as luzes acendem em sequência |
| `fish` | `fish-silver-and-koi`, `fish-trout-and-perch` e `salmon` | 28, 28, 24 | 3×2, 3×2, 3×1 | inteiro; cada um salta por código (`arching`, no `leap.py`), a partir da segunda pose |
| `ducks` | `ducks` e `rare-ducks` | 24 | 2×2 | inteiro, e um menor para longe; o pato branco é o mesmo desenho com outras cores |
| `rabbit` | `rabbit` | 20 | 2×2 | inteiro, e um menor para longe; o coelho branco é o mesmo desenho com outras cores |
| `squirrel` | `squirrel` | 32 | 2×2 | inteiro |
| `rat` | `rat` | 12 | 4×5 | inteiro; o `rodent.py` desenha a folha por código; corre, fareja, fica em pé e limpa o rosto |
| `adrift` | `bottle-and-boat` | 32 | 2×2 | inteiro |
| `canoe` | nenhuma: o `boat.py` desenha por código | | 24 | inteiro; uma remada completa |
| `balloons` | nenhuma: o `balloon.py` desenha por código | | 16 | inteiro; quatro balões, cada um apagado e em três poses do fogo |
| `gock` | `gock` | 18 | 3×2 | inteiro; a piscada é a pose sentada com um risco no lugar de cada olho |
| `butterfly` | `butterfly` | 20 | 2×2 | 1 / 2,25, com mais peso para as antenas e as pintas |
| `dragonfly` | `dragonfly` | 32 | 2×2 | inteiro |
| `firefly` | `firefly` | 24 | 2×2 | metade; a cauda é igual em todas as poses, na cor dos vagalumes pequenos |
| `frog` | `frog` | 16 | 2×2 | dois terços, com o olho desenhado de novo |
| `otter` | `otter` | 16 | 2×2 | inteiro |
| `turtle` | `turtle` | 16 | 2×2 | três quartos, sem as patas, que ficam debaixo d'água; o casco sobe aos poucos |
| `kingfisher` | `kingfisher` | 16 | 2×2 | metade; na volta ele leva o peixe da pose 4 |
| `woodpecker` | `woodpecker` | 16 | 2×2 | três quartos; a segunda pose é a bicada, com a cabeça um pouco para trás, para só o bico entrar na casca |
| `fox` | `fox`, `fox-standing` e `fox-walking` | 16 | 2×2, e `fox-standing` 2×1 | inteiro, e em 77% para longe; anda por código |
| `nessie` | `nessie` | 11 | 2×2 | inteiro; nada, olha em volta, sobe e mergulha por código |
| `owl` | `owl` e `owl-perched` | 20 | 2×2 | inteiro; bate as asas por código |
| `raccoon` | `raccoon-resting` | 20 | 2×2 | inteiro; anda por código, a partir da pose parada |
| `deer` | `deer-resting` | 16 | 2×2 | inteiro; anda por código, a partir da pose parada |
| `beaver` | `beaver` | 24 | 2×2 | inteiro |
| `heron` | `heron` | 16 | 2×2 | inteiro; bate as asas por código |
| `hummingbird` | `hummingbird` | 32 | 2×2 | inteiro; bate as asas por código |
| `bat` | `bat` | 32 | 2×2 | inteiro; bate as asas por código |
| `bee` | `bee` e `bee-resting` | 32 | 2×2 | inteiro |
| `crow` | `crow` e `crow-perched` | 32 | 2×2 | inteiro; bate as asas por código |
| `goose` | `goose` | 20 | 2×2 | inteiro |
| `loon` | `loon` e `loon-diving` | 24 | 2×2 | inteiro |
| `swan` | `swan` | 16 | 2×2 | inteiro |
| `amazon_parrot` | `amazon-parrot-flying`, `amazon-parrot-perched` e `amazon-parrot-walking` | 16, 20 e 20 | 2×2 | inteiro; bate as asas por código |
| `blue_and_yellow_macaw` | `blue-and-yellow-macaw-flying`, `blue-and-yellow-macaw-perched` e `blue-and-yellow-macaw-preening` | 16 | 2×2 | inteiro; bate as asas por código |
| `hyacinth_macaw` | `hyacinth-macaw-flying`, `hyacinth-macaw-perched`, `hyacinth-macaw-preening` e `hyacinth-macaw-calling` | 16 | 2×2 | inteiro; bate as asas por código |
| `scarlet_macaw` | `scarlet-macaw-flying`, `scarlet-macaw-perched` e `scarlet-macaw-tail-sway` | 16 | 2×2 | inteiro; bate as asas por código |
| `toco_toucan` | `toco-toucan-flying`, `toco-toucan-perched` e `toco-toucan-feeding` | 16, 20 e 20 | 2×2 | inteiro; bate as asas por código |
| `capybara` | `capybara-walking`, `capybara-resting`, `capybara-swimming` e `capybara-diving` | 24 | 2×2 | inteiro; anda por código, a partir da primeira pose da `capybara-walking` |
| `giant_anteater` | `giant-anteater` | 16 | 1 | inteiro; anda, fareja e come por código |
| `jaguar` | `jaguar` | 11 | 2×2 | inteiro, e 0,7 para os de longe; anda por código |
| `maned_wolf` | `maned-wolf` | 11 | 2×2 | inteiro, e 0,7 para os de longe; anda por código |
| `golden_lion_tamarin` | `golden-lion-tamarin` | 12 | 2×2 | inteiro; anda por código, a partir da terceira pose, e se inclina no salto |
| `sloth` | `sloth-climbing` e `sloth-sleeping` | 24 | 2×2 | inteiro; fica pendurado, com as mãos na primeira linha |
| `anaconda` | `anaconda-swimming` e `anaconda-diving` | 16 | 2×2 | inteiro, cortado na linha d’água da primeira pose do mergulho; rasteja por código |
| `caiman` | `caiman-swimming`, `caiman-diving` e `caiman-basking` | 16 | 2×2 | inteiro |
| `pink_river_dolphin` | `pink-river-dolphin-surfacing`, `pink-river-dolphin-diving` e `pink-river-dolphin-jumping` | 16 | 2×2 | inteiro; salta por código (`arching`, em `leap.py`), a partir da terceira pose |
| `blue_morpho` | `blue-morpho-flying` e `blue-morpho-resting` | 32 | 2×2 | inteiro |
| `snowshoe_hare` | `snowshoe-hare` | 16 | 2×2 | inteiro |
| `ermine` | `ermine` | 32 | 2×2 | inteiro |
| `cardinal` | `cardinal` e `cardinal-perched` | 32 | 2×1, 2×2 | inteiro; bate as asas por código |
| `snowy_owl` | `snowy-owl` e `snowy-owl-perched` | 16 | 2×1, 2×2 | inteiro; bate as asas por código |
| `moose` | `moose` | 16 | 1 | inteiro; anda, pisca e abaixa a cabeça por código |
| `wolf` | `wolf` | 12 | 2×2 | inteiro; anda e pisca por código |
| `bear` | `bear` | 12 | 2×2 | inteiro; anda e pisca por código |
| `polar_bear` | `polar-bear` | 12 | 2×2 | inteiro; anda e pisca por código |
| `dog` | `dog` | 16 | 2×2 | inteiro; anda, pisca e respira por código |
| `cat` | `cat` | 24 | 2×2 | inteiro; anda e respira por código, e o laranja é o cinza com outras cores |
| `penguin` | `penguin`, `penguin-sliding` | 16 | 2×2 | inteiro; os pés e a piscada são por código |
| `horse` | `horse` | 8 | 2×2 | inteiro; anda, pisca e abaixa o pescoço por código, e o preto e o branco são o marrom com outras cores |
| `cow` | `cow` | 8 | 2×2 | inteiro; anda, pisca e abaixa o pescoço por código |
| `sheep` | `sheep` | 16 | 2×2 | inteiro; anda e pisca por código |
| `pig` | `pig` | 16 | 2×2 | inteiro; anda e pisca por código |
| `wild_boar` | `wild-boar` | 16 | 2×2 | inteiro; anda e pisca por código |
| `chickens` | `hen`, `rooster-and-chicks` | 24, 20 | 2×2 | inteiro; a galinha, o galo e o pintinho andam por código, e a galinha pisca |
| `tiger` | `tiger` | 8 | 2×2 | inteiro; anda e pisca por código, e o branco é o laranja em outras cores |
| `lion` | `lion` | 8 | 2×2 | inteiro; anda e pisca por código |
| `lioness` | `lioness` | 8 | 2×2 | inteiro; anda e pisca por código |
| `elephant` | `elephant` | 8 | 2×2 | inteiro; anda e pisca por código |
| `rhinoceros` | `rhinoceros` | 8 | 2×2 | inteiro; anda, pisca e dobra o pescoço por código |
| `hippopotamus` | `hippopotamus` | 8 | 2×2 | inteiro; anda, pisca e dobra o pescoço por código |
| `giraffe` | `giraffe` | 8 | 3×1 | inteiro; anda, pisca e dobra o pescoço por código |
| `zebra` | `zebra` | 8 | 2×2 | inteiro; anda, pisca e dobra o pescoço por código |
| `ostrich` | `ostrich` | 8 | 2×2 | inteiro; anda, pisca e dobra o pescoço por código |
| `flamingo` | `flamingo` | 12 | 2×2 | inteiro; anda, pisca e dobra o pescoço por código |
| `capuchin_monkey` | `capuchin-monkey` | 16 | 2×2 | inteiro; anda e pisca por código |
| `chimpanzee` | `chimpanzee` | 8 | 2×2 | inteiro; anda e pisca por código |
| `gorilla` | `gorilla` | 8 | 2×2 | inteiro; anda e pisca por código |
| `orangutan` | `orangutan` | 8 | 2×2 | inteiro; anda e pisca por código |
| `meerkat` | `meerkat` | 20 | 2×2 | inteiro; anda e pisca por código |
| `kangaroo` | `kangaroo` | 8 | 2×2 | inteiro; pula e pisca por código |
| `koala` | `koala` | 20 | 2×2 | inteiro; anda e pisca por código |
| `panda` | `panda` | 12 | 2×2 | inteiro; anda como os ursos, por código |
| `goat` | `goat` | 12 | 2×2 | inteiro; anda e pisca por código, e as outras poses são as da folha |
| `billy_goat` | `billy-goat` | 12 | 2×2 | inteiro; anda e pisca por código, e as outras poses são as da folha |
| `donkey` | `donkey` | 8 | 2×2 | inteiro; anda e pisca por código, e as outras poses são as da folha |
| `camel` | `camel` | 8 | 2×2 | inteiro; anda e pisca por código, com as duas pernas do mesmo lado juntas, e as outras poses são as da folha |
| `dromedary` | `dromedary` | 8 | 2×2 | inteiro; anda e pisca por código, com as duas pernas do mesmo lado juntas, e as outras poses são as da folha |
| `leopard` | `leopard` | 8 | 2×2 | inteiro; anda e pisca por código, e as outras poses são as da folha |
| `cheetah` | `cheetah` | 8 | 2×2 | inteiro; anda e pisca por código, e as outras poses são as da folha |

## A imagem de um bicho

`animals/crow/crow.png` tem todas as poses do corvo: uma linha por movimento, da esquerda para a direita. As poses de uma linha têm o mesmo
tamanho, e há um pixel vazio entre duas poses e entre duas linhas. O `sheet`, no `animal.json`, diz como cortar, da linha de cima para
baixo, e o `convert.py` escreve isso sozinho:

```json
"sheet": [
  {
    "name": "near",
    "size": [18, 14],
    "poses": 6
  },
  {
    "name": "perched",
    "size": [16, 12],
    "poses": 4
  }
]
```

As poses se chamam `near-1`, `near-2` e assim por diante, e são esses os nomes que o `drawings`, do `animal.json`, usa.

## Caminhadas feitas por código

A raposa, a onça, o lobo-guará, o tamanduá, a capivara, o veado, o guaxinim, o mico-leão-dourado, o alce, o lobo, o cachorro
e o gato têm um desenho só para andar. O `walk.py` faz as 12 poses a partir dele: as patas recuam no chão e dobram no ar, o corpo sobe e desce um quadradinho, e a cauda balança. Os
quadradinhos só mudam de lugar, então nada borra, e o corpo é o mesmo em todas as poses. Um quadradinho nunca fica
sobrando sozinho em uma perna ou no rabo, e os buraquinhos entre duas pernas que se cruzam são fechados. O que você marca como perna da frente
do corpo não pode ter quadradinhos da de trás: eles andariam junto com ela.

A versão de longe é o mesmo desenho, reduzido uma vez e só depois posto para andar. Se cada pose fosse reduzida sozinha, o bicho tremeria.

O que ele precisa saber de um desenho fica no `walks.json`, em quadradinhos a partir do canto de cima, à esquerda:

| Campo | O que diz |
|---|---|
| `gait` | `walk` (passo) para os lentos, `trot` (trote) para os leves, `pace` para quem mexe quase juntas as duas pernas do mesmo lado. Para duas pernas, veja abaixo |
| `legs` | As quatro patas. `near` são as da frente do corpo, `far` as de trás dele |
| `cut` | Onde a pata está: `[linha, de, até]`, daquela linha para baixo até a próxima |
| `like` | Pata copiada de outra, para quando o desenho a esconde; `tones` a deixa mais escura |
| `hip`, `joint`, `lean` | A coluna de onde ela sai, quantas linhas para dentro do corpo, e quanto o pé fica à frente |
| `wide` | A largura mínima das patas de trás e da frente, da coxa até em cima do pé; para desenhos de pernas finas |
| `foot` | Quantos quadradinhos o pé é mais largo que a perna: 1, se não disser |
| `clear` | O que é apagado embaixo do corpo, para as patas do desenho saírem: `[linha, de, até]` |
| `tail` | Onde ela começa (`root`, e a linha em `from`), e quanto balança |
| `poses` | Quantas são em um ciclo: 12, se não disser. |
| `reach`, `folds` | O tamanho do passo e quanto a perna dobra no ar, em relação aos do andar dele: 0.7 e 0.5 para o coala |

O `convert.py` mostra o `stride` para pôr no `animal.json`, para os pés não escorregarem. Com 12 poses, uma `speed` perto de 6 vezes o
`stride` dá um ciclo por segundo, mais ou menos.

O desenho serve quando as quatro patas estão separadas e retas, e a cauda não encosta nelas. Para pedir um:

```text
Abra [CAMINHO COMPLETO DE UMA FOLHA APROVADA, como C:\...\drawings\jaguar\jaguar.png] e use só como referência de estilo. Desenhe [BICHO], uma pose só, parado em pé, de lado e virado para a direita.

PATAS: as quatro no chão, retas e separadas umas das outras, com o fundo aparecendo entre elas. Coxas fortes, e canelas com pelo menos 3 quadradinhos de largura. As duas de trás do corpo são mais escuras.
CAUDA: levantada, sem encostar nas patas nem no chão.
TAMANHO: cerca de [LARGURA]×[ALTURA] quadradinhos. No máximo 48 cores.
ESTILO: pixel art de 32 bits, com até seis tons para cada parte do corpo, em manchas arredondadas de três ou mais quadradinhos. Quadrados grandes e nítidos de exatamente [LADO]×[LADO] px, todos na mesma grade, cada um de uma cor só. Sem contorno, degradê, borda suavizada, brilho ou transparência.
IMAGEM: 1536×1024, paisagem, com o fundo todo liso em magenta puro, #FF00FF. Sem chão, grama, sombra ou texto.

Salve em [CAMINHO COMPLETO, como C:\...\new\puma.png].
```

### Bichos grandes e macacos

Perna grande que se inclina fica com o pé comprido e o tornozelo fino. Por isso o `puppet.py` faz o andar do
elefante, do hipopótamo, da girafa, dos macacos e do panda: ele corta cada perna do desenho em ossos, e cada osso gira
inteiro em volta da articulação. A perna fica tão grossa no ar quanto no chão, com as marcas do desenho. O `cycle`, no `walks.json`, é o que
escolhe esse andar:

| Campo | O que diz |
|---|---|
| `cycle`, `go` | Quantos quadradinhos ele avança em um ciclo e quantos em cada pose: 1, se não disser, e então há uma pose por quadradinho |
| `joints` | De cada perna: `[coluna, linha]` do quadril, do joelho, do jarrete ou punho e do tornozelo. A perna de trás de um macaco não tem jarrete |
| `thick` | De cada perna: quanto ela vai para cada lado em cada articulação |
| `cut`, `within` | De cada perna: `[linha, de, até]`, onde ela está embaixo do corpo, e o máximo que pode pegar dentro dele |
| `hold`, `rump` | De uma perna de perto: o corpo fica como está até a linha `hold`, e o que está atrás da coluna `rump` vai junto com a perna |
| `far`, `side` | Quanto o quadril das pernas de longe fica à frente do das de perto; `side` vale para uma perna só |
| `down` | Que parte do ciclo o pé passa no chão |
| `moves` | Das pernas de trás e das da frente: `lift`, a altura do pé; `rolls`, quanto o calcanhar sobe antes de sair do chão, e a partir de quando; `hangs`, quanto o pé dobra no ar |
| `broad`, `dim` | Pernas mais largas que no desenho, e as de longe mais escuras que nele |
| `hangs` | `true` quando a cauda pende ao lado da perna de trás |
| `soft` | A partir de que linha, para baixo, some o quadradinho solto ou que sobra na borda de uma perna |
| `flows` | O corpo vai junto com a coxa e o ombro de perto, mais quanto mais perto deles: a coluna em que a coxa termina, as do ombro, de e até, e a coluna a partir da qual nada se mexe |

`clear` e `tail` são os mesmos de cima.

### Os que levam a coxa e o ombro junto

Com listras, ou com a coxa e o ombro à mostra, a perna que gira sozinha parece descolada do corpo. Por isso o `stride.py` não corta nem
pinta nada: cada linha do desenho desliza, a coxa e o ombro vão junto com a perna, e o flanco entre eles estica. Os passos são os do
`puppet.py`, ou os de um cavalo com `"gait": "hoof"`. O `slide`, no `walks.json`, é o que escolhe esse andar. Andam assim
os felinos grandes, a zebra, o tamanduá, o mico-leão-dourado, o lobo, o cachorro, o alce, o cervo, o javali, o rinoceronte,
a cabra, o bode, o burro e os camelos:

| Campo | O que diz |
|---|---|
| `slide` | `hind`: a linha em que a coxa começa a se mexer e as colunas dela, de e até. `front`: o mesmo para o ombro, e a coluna a partir da qual nada se mexe. `rump`: até que linha a garupa fica parada com a cauda. `most`: quantos quadradinhos a coxa e o ombro vão para trás e para a frente. `whole`: as pernas, `hind` ou `front`, em que o osso abaixo do corpo nunca estica |
| `side`, `tones` | Numa perna de longe, quantos quadradinhos ela fica à frente da de perto, no lugar de `far`; e as cores dela, como no `walk.py` |
| `paw` | A linha em que o pé começa: dali para baixo ele é uma peça só |
| `hold` | De uma perna de perto: a linha em que ela sai do corpo |
| `shade` | De uma perna de longe: até que linha a sombra do corpo fica sobre ela |
| `ahead` | Quanto à frente do quadril pisam os pés de trás (`hind`) e os da frente (`front`), para não se encostarem |

`joints`, `cut`, `cycle`, `far`, `down`, `moves`, `clear` e `tail` são os mesmos de cima.

### Ursos e pinguim

Os dois ursos também andam com o `puppet.py`, com `"gait": "prowl"`. Os tempos são os de um urso-pardo de verdade, em vídeo: a pata da frente
pisa logo depois da de trás do mesmo lado. O corpo avança um quadradinho em cada uma das 32 poses, então o `stride` é 2, e um `speed` de 21 é
o passo do urso de verdade.

O pinguim tem duas pernas. A receita usa o corpo dos três desenhos da folha e faz os pés por código.

### Bichos de casco

O `hoof.py` faz o mesmo para o cavalo, a vaca e outros parecidos, com `"gait": "hoof"` no `walks.json`. As articulações vêm das fotos de um
cavalo e de um boi andando, de Muybridge, de 1887.

| Campo | O que diz |
|---|---|
| `like` | de quem são os passos: `horse` ou `cow` |
| `rump`, `elbow`, `under` | as colunas da garupa e do cotovelo, e a linha onde a barriga termina |
| `hip`, `stifle`, `shoulder` | onde a coxa começa, a que distância fica o joelho e onde a pata da frente entra no corpo |
| `wide` | a largura de cada pata, de cima até o casco |
| `straight` | 1 para a pata de trás reta como uma coluna, como a da vaca; sem ele, o jarrete aparece |
| `clear`, `paint` | as pernas do desenho que saem e a barriga pintada no lugar delas |
| `inks`, `shades` | as cores das pernas e os tons delas, de trás para a frente de cada pata |
| `toe` | o comprimento do casco no ar: 2, se não disser |

### Aves que andam, e canguru

Também basta um desenho, parado nas duas pernas. As pernas têm articulações e são pintadas em cada pose, e o resto é o desenho. A receita é o
mesmo `walking(...)`, e o `walks.json` tem estes campos, em quadradinhos:

| Campo | O que diz |
|---|---|
| `gait` | `strut` para ave, `bound` para canguru |
| `hip` | De onde as pernas saem do corpo: `[coluna, linha]` |
| `clear` | O que é apagado embaixo do corpo, para as pernas do desenho saírem: `[linha, de, até]` |
| `inks` | As cores. A ave tem `leg`, `far` e, se forem outras, `thigh`, `foot`, `far thigh` e `far foot`. |
| `shades` | Os tons da perna de perto (`near`) e da de longe (`far`), de trás para a frente. O canguru tem também os do pé, `near foot` e `far foot`, e `claw`, a cor dos dedos |
| `wide`, `toes`, `neck` | Da ave: a largura da perna em cima, no tornozelo e no pé; os dedos para a frente e para trás; e `from`, `base`, `head` e `nods`, para a cabeça ficar para trás e depois alcançar o corpo |
| `bobs` | De uma ave: 0 para quem tem perna curta, para o corpo não descer a cada passo |
| `bends`, `sole` | De uma ave: quanto as pernas ficam dobradas, 1.03 se não disser e 1.01 para as compridas; e quantas linhas o pé tem |
| `tail`, `foot`, `round`, `high` | Do canguru: a coluna onde a cauda acaba e o corpo começa, o comprimento do pé, a grossura da perna e a altura do pulo |
| `rise`, `land`, `ahead` | Do canguru: quantos quadradinhos o quadril fica mais alto ao sair do chão e ao pousar, para a perna esticar, e quanto o pé fica à frente do quadril |
| `sole`, `trail`, `fold` | Do canguru: a grossura do pé no calcanhar, onde os dedos dobram e na ponta; quanto ele vira para trás no ar, em graus, e até que parte do voo; e por onde o calcanhar passa quando a perna dobra, em comprimentos da perna |
| `over` | Do canguru: acima desta linha a perna não cobre as marcas do desenho |
| `poses` | Quantas são em um ciclo: 12 para ave e 16 para canguru, se não disser. 6 bastam para um pintinho |

O `stride` do canguru é um pulo inteiro. Dê a ele `pauses` no `animal.json`, como `[0.05, 0.4]`, para ele só parar no chão.

### Um desenho em outras cores

`dyed(poses, {'#7a4a2b': '#2b272c'})` dá as mesmas poses com algumas cores trocadas, como o gato laranja a partir do cinza. Peça uma folha em que
cada parte, como o pelo e a crina, tenha cores só dela.

## Asas batidas por código

As araras, o papagaio, o tucano, as corujas, a garça, o corvo, o cardeal, o beija-flor e o morcego têm dois desenhos para voar: com as asas para cima e
com as asas para baixo. O `wing.py` faz as poses do meio: o corpo fica parado, e a asa só encurta e alonga a partir do ombro. Para encurtar,
ele deixa de fora as mesmas linhas da asa inteira, então nada borra e as listras continuam inteiras.

Na receita, `flaps('owl')` faz 8 poses da folha `owl`, e `flaps('crow', 6)` faz 6, que bastam para os pequenos. O número é sempre par, para
nenhuma pose mostrar a asa exatamente de lado, que vira um bloco reto. Ele lê a primeira e a última pose da folha. As outras só ajudam a
separar a asa do corpo, e uma folha nova não precisa delas: peça só as duas, uma ao lado da outra, e use `rows=1`.

Se a asa tem a cor do corpo, como na arara-vermelha, `like` aponta para a folha de outra ave com a mesma forma, que mostra onde ela está.

No `animal.json`, `going` leva as poses de ida e de volta: 1, 2… 8, 7… 2. Com mais poses, aumente o `beat`, ou diminua o `stride`, para a
ave não bater as asas mais devagar.

A borboleta, a borboleta-azul, a libélula, a abelha, o vagalume e o martim-pescador usam os desenhos da folha, como estão. O que a ave faz
pousada também vem de desenhos.

Para pedir as duas poses:

```text
Abra [CAMINHO COMPLETO DE UMA FOLHA APROVADA, como C:\...\drawings\toco_toucan\toco-toucan-flying.png] e use só como referência de estilo. Desenhe [AVE] voando, de lado e virada para a direita, em duas poses, uma ao lado da outra.

- Esquerda: as duas asas para cima.
- Direita: as duas asas para baixo.
Só as asas mudam. A cabeça, o corpo e a cauda são idênticos nas duas, quadradinho por quadradinho, e ficam no mesmo lugar de cada metade.
ASAS: presas no mesmo ponto das costas, abertas para trás, com a de trás do corpo mais escura e aparecendo à frente da outra.
TAMANHO: cerca de [LARGURA]×[ALTURA] quadradinhos em cada pose. No máximo 48 cores.
ESTILO: pixel art de 32 bits, com até seis tons para cada parte do corpo, em manchas arredondadas de três ou mais quadradinhos. Quadrados grandes e nítidos de exatamente [LADO]×[LADO] px, todos na mesma grade, cada um de uma cor só. Sem contorno, degradê, borda suavizada, brilho ou transparência.
IMAGEM: 1536×1024, paisagem, com o fundo todo liso em magenta puro, #FF00FF. Sem céu, nuvem, sombra ou texto.

Salve em [CAMINHO COMPLETO, como C:\...\new\gaviao.png].
```

## Cobra que rasteja por código

O `slither.py` faz as 18 poses da sucuri em terra a partir da folha dela nadando. Ele tira as ondas do corpo, o que dá as cores de cada
coluna, e põe as ondas de volta um quadradinho adiante em cada pose. A cabeça é a mesma em todas, e o rabo termina em ponta.

No `animal.json`, o `stride` é 2, porque duas poses passam em cada passo: as curvas ficam paradas no chão, e o corpo passa por elas.

## Monstro que nada por código

O `monster.py` mexe a Nessie a partir de quatro desenhos: com o pescoço baixo, com o pescoço erguido, olhando para trás, e a cauda com o arco das
costas. As corcovas sobem e descem uma depois da outra, o pescoço sai da água aos poucos, e no mergulho passam as costas e depois a cauda. As
partes ficam separadas na folha, com colunas vazias entre elas, e todas terminam na linha d’água.

## Como usar o conversor

Precisa do Python 3.9 ou mais novo e do Pillow (`pip install pillow`). Na pasta `scripts`:

- `python convert.py` faz as imagens de todos os bichos.
- `python convert.py fox frog` faz só as desses.
- `python convert.py --new` faz as das folhas que estão na `new`, sem mexer na `animals`.
- `python convert.py --to PASTA` escreve em outra pasta, sem mexer na `animals`.

Para mudar o tamanho de um bicho, troque `half`, `fewer` ou `scaled` na receita dele, em `convert.py`.

## Editar um desenho à mão

- **Pela folha:** pinte quadradinhos inteiros, do lado que está na tabela, com lápis e sem suavização, porque só o meio de cada um é lido.
  Depois rode o `convert.py` e o `install.py`.
- **Pela imagem:** um pixel é um quadradinho da cena, e todas as poses ficam lado a lado. É o melhor jeito para os bichos reduzidos, mas
  rodar o `convert.py` para o mesmo bicho apaga a edição. Não mude uma pose de lugar nem pinte o pixel vazio entre duas: o que sai do lugar é
  cortado. Para aumentar uma pose, mude também o `size`.

## Estilo visual

Todos os bichos precisam parecer desenhados pela mesma pessoa. As folhas aprovadas seguem estas regras:

| O quê | Regra |
|---|---|
| Folha | 1536×1024, fundo liso `#FF00FF`, e nada de magenta no bicho |
| Quadradinhos | Todos do mesmo tamanho e na mesma grade, cada um de uma cor só |
| Cores | 32 bits: até 48 por bicho e até seis tons para cada parte do corpo, em manchas arredondadas de três ou mais quadradinhos. Os bichos antigos têm de 5 a 16 |
| Luz | Suave, vinda de cima, com os tons escuros embaixo do corpo |
| Bordas | Sem contorno preto, degradê, suavização, brilho ou transparência |
| Direção | De lado, virado para a direita; o Gock espelha quando ele vai para a esquerda |
| Poses | O mesmo bicho em todas: tamanho, cores e corpo não mudam, só as partes que se mexem |
| Em volta | Nada: sem chão, água, sombra, texto, moldura ou linhas de grade |

Bicho que nada termina em uma linha reta, na altura da água, sem os pés. Bicho que voa fica com o corpo parado, e só as asas mudam.

**Tamanho.** Peça o bicho com a quantidade de quadradinhos que ele vai ter na cena. Uma folha com mais quadradinhos precisa ser reduzida, e
os bichos pequenos viram um borrão. Compare com os que já estão prontos, em quadradinhos:

| Bicho | Tamanho | Bicho | Tamanho |
|---|---|---|---|
| Vagalume | 7×7 | Coelho sentado | 20×23 |
| Borboleta | 9×7 | Pato | 25×16 |
| Sapo sentado | 14×10 | Tartaruga | 29×8 |
| Esquilo sentado | 15×11 | Raposa | 37×21 |
| Abelha | 6×5 | Cervo | 38×25 |

Depois escolha o lado do quadrado, para uma folha com 2×2 poses:

| Bicho de até | Lado |
|---|---|
| 20×13 quadradinhos | 32 |
| 28×18 quadradinhos | 24 |
| 34×23 quadradinhos | 20 |
| 42×28 quadradinhos | 16 |
| 60×38 quadradinhos | 12 |
| 92×60 quadradinhos | 8 |

### Prompt

Passe o caminho completo de uma folha aprovada de um bicho parecido, como `drawings/fox/fox.png`, e troque o que está entre colchetes.

```text
Abra [CAMINHO COMPLETO DA FOLHA APROVADA] e use só como referência de estilo: mesmo tipo de quadradinho, de sombra e de detalhe. Desenhe [BICHO].

POSES (2 colunas e 2 linhas, todas viradas para a direita, o mesmo bicho nas quatro, com o mesmo tamanho e as mesmas cores)
- Em cima, à esquerda: [POSE 1]
- Em cima, à direita: [POSE 2]
- Embaixo, à esquerda: [POSE 3]
- Embaixo, à direita: [POSE 4]
Só mudam as partes que se mexem. O resto do corpo é idêntico, quadradinho por quadradinho.

TAMANHO: cerca de [LARGURA]×[ALTURA] quadradinhos em cada pose.

CORES: [CORES, por exemplo: pelo vermelho #ed3f26, sombra #bc171d, peito #fddfbc, patas escuras #75111e]. No máximo 48 cores no total.

ESTILO: pixel art de 32 bits, com até seis tons para cada parte do corpo, em manchas arredondadas de três ou mais quadradinhos. Quadrados grandes e nítidos de exatamente [LADO]×[LADO] px, todos do mesmo tamanho e na mesma grade, cada um de uma cor só. Luz suave vinda de cima, mais escuro embaixo do corpo. Sem contorno preto, degradê, borda suavizada, brilho ou transparência.

IMAGEM: 1536×1024, paisagem. Fundo todo liso em magenta puro, #FF00FF, e nada de magenta no bicho. Cada pose inteira e separada das outras.

NÃO INCLUIR: chão, grama, água, sombra no chão, texto, moldura, linhas de grade.
```

### Antes de aprovar

- Os quadradinhos são exatos. Se não forem, o conversor pega cores erradas.
- O corpo é o mesmo em todas as poses. Se não for, o bicho treme quando anda.
- O tamanho está certo ao lado dos outros na cena.

Parte disso um programa confere, e diz `OK` ou o que está errado: `python check.py ../new/horse.png 8 2x2 64x48`, com o lado dos quadradinhos,
as colunas e linhas de poses, e o máximo de quadradinhos de uma pose.

Se algum desses falhar, peça a folha de novo, dizendo o que está errado, em vez de consertar na receita.

## Aprovar uma folha nova

1. Salve a folha em `new`. Para refazer um bicho, use o nome da folha atual dele, como `fox.png`.
2. Rode `python convert.py --new`. As imagens vão para `new/preview`, que é refeita a cada vez. Se o bicho usa duas folhas e só uma está na
   `new`, a outra vem da `drawings`.
3. Se ficaram boas, mova a folha para a pasta do bicho na `drawings`, no lugar da antiga, e rode `python convert.py fox` para atualizar a `animals`.

Um bicho refeito só aproveita a receita atual se o lado do quadrado e as poses forem os mesmos.

## Adicionar um bicho

1. Salve a folha dele, feita no estilo visual acima, em `new`.
2. Ponha o lado do quadrado dela em `SIZE`, em `tools.py`.
3. Escreva a receita em `convert.py`, e ponha na lista `RECIPES`. Se ele anda em quatro patas, um desenho basta: veja "Caminhadas feitas por código". Se ele voa, dois: veja "Asas batidas por código".
4. Aprove a folha, como explicado acima.
5. O `convert.py` começa o `animal.json` dele, na pasta em `animals`, com o `sheet`. Escreva o resto, partindo do de um bicho parecido.

## Como o Gock pega os bichos

Em Preferências → Wallpapers → Dinâmicos, **Atualizar bichos** lê `animals` na branch `main` deste repositório. Ele baixa só os
bichos que mudaram desde a última vez, e deixa a cena como está se algum deles tiver erro.

`scenes`, no `animal.json`, tem as pastas das cenas que recebem o bicho, como `"scenes": ["whispering-lake"]`. Um bicho com a lista vazia está pronto e espera a cena dele: não vai para nenhuma.

Para testar os bichos antes de publicar, ponha em `GOCK_SPRITES_DIR` o caminho completo do seu clone e abra o Gock de novo. Ele passa a ler
dali.

## Levar bichos para uma cena

Na pasta `scripts`, `python install.py PASTA-DA-CENA fox frog` copia a imagem de cada um e põe os bichos no `animals.json` da cena. Um bicho que a
cena já tem é trocado.

Depois, nesse `animals.json`, refaça `places`: os caminhos e as áreas são do Whispering Lake, e cada cenário tem os seus. Confira também
`weathers` e `chance`.

A `chance` é em %, por estação e hora do dia. O que não está escrito é 0, e um número só vale para a estação inteira, ou para o ano:

```json
"chance": {
  "spring": {
    "sunrise": 45,
    "sunset": 40
  },
  "summer": 20
}
```

`kinds` tem as variações de um bicho, como o pato branco: cada uma tem a sua `chance` e as suas poses, `flock` para quantos ao mesmo
tempo, e `needs` para quem só vem com outro, como os filhotes com um pato: eles vão em fila atrás, na água ou em terra. Uma delas fica sem `chance`, e leva o que sobra.

O mesmo bicho pode se mover de mais de um jeito. `moves` é como ele anda em todos os lugares, e um lugar pode ter o seu, com as imagens
que combinam. Este anda na margem e nada no lago:

```json
"moves": "visit",
"speed": 11,
"places": [
  {
    "name": "right bank",
    "drawing": "near",
    "path": [[674, 351], [545, 349]]
  },
  {
    "name": "open water",
    "drawing": "swimming",
    "moves": "dive",
    "speed": 7,
    "stay": [50, 110]
  }
]
```

Um desenho que nenhum lugar usa nunca aparece. Os movimentos são `fly`, `swim`, `drift`, `jump`, `visit`, `flit`, `dive`, `plunge`, `slide`, `row` e `float`. Um
lugar com `moves` começa do zero: fora `speed` e `flock`, não aproveita nada do bicho.

O `slide` é para o lago congelado, como o pinguim: ele entra andando, se joga de barriga, desliza, levanta e fica um pouco (`pauses`). Só vem
nas estações que o `manifest.gockscene` da cena lista em `frozen`. O desenho pode ter `diving`, para quando se joga; `sliding`, cuja última pose
é a de quando ele se empurra; e `rising`, para quando levanta.

O `row` é para um barco com alguém dentro, como a canoa: ele atravessa o lago de um lado ao outro e descansa de vez em quando (`stay`). As poses
são uma remada completa, desde que a pá entra na água, e o descanso é com a pá no ar, perto de três quartos delas. As cores em `lights` são a
lanterna, que fica acesa, e `glow` é a cor da luz dela no barco e na água.

O `float` é para um balão, bem longe, atrás dos morros: ele vai para onde o vento sopra, de uma ponta do `path` à outra, desce devagar e acende
o fogo para subir. `going` é o desenho com o fogo apagado, e `rising` são as poses do fogo, com as cores dele em `lights`. Passa por trás das
árvores e das montanhas, e não vem com vento forte.

Os da água (`swim`, `drift`, `jump`, `dive`, `plunge`, `slide` e `row`) não têm `path`: andam pelo lago todo, cada vez por um caminho. Para ficarem só em uma parte,
dê ao lugar um `shape`. Quanto mais longe, menores o Gock os pinta, então basta um desenho: faça-o para o meio do lago. Quem nada dá
meia-volta na margem até achar uma saída; o que boia afunda ali.

As saídas são os lados da imagem aonde a água chega. Onde ela continua atrás de alguma coisa, como um tronco, diga isso no
`manifest.gockscene` da cena, dentro de `map`, com uma linha que ninguém vê:

```json
"openings": [
  {
    "name": "behind the near tree",
    "from": [20, 231],
    "to": [20, 262]
  }
]
```

Quem visita a margem pode ir embora pela água, como o sapo: dê ao lugar um `leap`, o ponto da água para onde ele pula, como
`"leap": [176, 305]`. Sem isso, ele volta pelo caminho.

Se um bicho ficar grande ou pequeno demais ali, dê um `scale` àquele lugar, de 0.67 a 1.5:

```json
"places": [
  {
    "name": "far shore",
    "drawing": "near",
    "scale": 0.75,
    "path": [[-20, 180], [90, 176]]
  }
]
```

O Gock pinta a mesma imagem com quadradinhos menores ou maiores, e a velocidade acompanha. Não é preciso converter a folha de novo. Os
quadradinhos são arredondados para pixels inteiros de cada monitor: 0.75 sai 67% em Full HD e 75% em 2560×1440. Para um tamanho fora
dessa faixa, peça uma folha nova.

A Nessie (`nessie`) é só do pack do Lago Ness.
