# Sprites

[English](README.md) | [Português](README.pt-BR.md) | **Español**

Los animales de los fondos de pantalla dinámicos de Gock, y el conversor que transforma las hojas dibujadas por ChatGPT en las sprite sheets que usa la escena.

| Carpeta | Qué contiene |
|---|---|
| `drawings` | Las hojas aprobadas, como las dibujó ChatGPT, con el fondo magenta. Una carpeta por animal |
| `scripts` | Los programas que transforman las hojas en las sprite sheets finales y llevan los animales a una escena |
| `animals` | Los animales listos para Gock. Una carpeta por animal: su imagen, con todas las poses, y el `animal.json`, que dice cómo se mueve, cuándo viene y con qué probabilidad |
| `decor` | Los adornos de cada fiesta, como Halloween y Navidad: `decor.png`, que `decor.py` dibuja por código, y un `feasts.json` para cada escena. Copia los dos a la carpeta de la escena |

Las carpetas deben estar una al lado de la otra, con esos nombres: el conversor lee `drawings` y escribe en `animals`.
Las hojas que aún esperan aprobación van en la carpeta `new`, junto a ellas. Está solo en tu PC: git la ignora.
Una hoja que usan dos animales está en la carpeta de uno de ellos: `ufo-and-birds` está en `ufo`, y también hace los `birds`.

## Por qué las imágenes son tan pequeñas

En la hoja, cada cuadrado del pixel art mide de 16 a 32 píxeles de lado, todos del mismo color. La escena es una cuadrícula de 640×360
cuadrados, y Gock la amplía para llenar la pantalla. Por eso la imagen solo necesita un píxel por cada cuadrado.

El zorro es un ejemplo: mide 37 cuadrados de ancho en la hoja, y 37 píxeles en la imagen. Es el mismo dibujo, sin perder nada.

Los animales más pequeños pierden algo de detalle, porque su hoja tiene más cuadrados de los que caben en su tamaño en la escena. El
conversor junta varios en uno.

## Cómo una hoja se convierte en imágenes

1. La hoja se divide en cuadrados del lado indicado en la tabla, y se toma el color del centro de cada uno. El magenta (`#FF00FF`) es
   transparente.
2. Se separan las poses, según las columnas y filas de la tabla.
3. Las poses de un mismo movimiento van en marcos del mismo tamaño, con el cuerpo en el mismo lugar, para que el animal no tiemble.
4. La imagen se reduce, si la tabla lo pide. Cada cuadrado nuevo toma el color que más lo cubre, y los ojos pesan más.
5. Se recorta el borde vacío, y todas las poses van a un solo PNG transparente, con un píxel por cuadrado.

| Animal | Hoja | Lado del cuadrado | Poses | Tamaño en la escena y retoques |
|---|---|---|---|---|
| `birds` | `ufo-and-birds`, mitad inferior | 32 | 4×1 | entero |
| `ufo` | `ufo-and-birds`, mitad superior | 32 | 1 | entero; las luces se encienden una tras otra |
| `fish` | `fish-silver-and-koi`, `fish-trout-and-perch` y `salmon` | 28, 28, 24 | 3×2, 3×2, 3×1 | entero; cada uno salta por código (`arching`, en `leap.py`), a partir de la segunda pose |
| `ducks` | `ducks` y `rare-ducks` | 24 | 2×2 | entero, y uno menor para lejos; el pato blanco es el mismo dibujo con otros colores |
| `rabbit` | `rabbit` | 20 | 2×2 | entero, y uno menor para lejos; el conejo blanco es el mismo dibujo con otros colores |
| `squirrel` | `squirrel` | 32 | 2×2 | entero |
| `rat` | `rat` | 12 | 4×5 | entero; `rodent.py` dibuja la hoja por código; corre, olfatea, se pone de pie y se limpia la cara |
| `adrift` | `bottle-and-boat` | 32 | 2×2 | entero |
| `canoe` | ninguna: `boat.py` la dibuja por código | | 24 | entero; una palada completa |
| `balloons` | ninguna: `balloon.py` los dibuja por código | | 16 | entero; cuatro globos, cada uno apagado y en tres poses de la llama |
| `gock` | `gock` | 18 | 3×2 | entero; el parpadeo es la pose sentada con una raya en lugar de cada ojo |
| `butterfly` | `butterfly` | 20 | 2×2 | 1 / 2,25, con más peso para las antenas y las manchas |
| `dragonfly` | `dragonfly` | 32 | 2×2 | entero |
| `firefly` | `firefly` | 24 | 2×2 | la mitad; la cola es igual en todas las poses, del color de las luciérnagas pequeñas |
| `frog` | `frog` | 16 | 2×2 | dos tercios, con el ojo dibujado de nuevo |
| `otter` | `otter` | 16 | 2×2 | entero |
| `turtle` | `turtle` | 16 | 2×2 | tres cuartos, sin las patas, que quedan bajo el agua; el caparazón sube poco a poco |
| `kingfisher` | `kingfisher` | 16 | 2×2 | la mitad; al volver lleva el pez de la pose 4 |
| `woodpecker` | `woodpecker` | 16 | 2×2 | tres cuartos; la segunda pose es el golpe, con la cabeza un poco atrás, para que solo el pico entre en la corteza |
| `fox` | `fox`, `fox-standing` y `fox-walking` | 16 | 2×2, y `fox-standing` 2×1 | entero, y al 77% para lejos; camina por código |
| `nessie` | `nessie` | 11 | 2×2 | entero; nada, mira alrededor, sube y se sumerge por código |
| `owl` | `owl` y `owl-perched` | 20 | 2×2 | entero; bate las alas por código |
| `raccoon` | `raccoon-resting` | 20 | 2×2 | entero; camina por código, a partir de la pose parada |
| `deer` | `deer-resting` | 16 | 2×2 | entero; camina por código, a partir de la pose parada |
| `beaver` | `beaver` | 24 | 2×2 | entero |
| `heron` | `heron` | 16 | 2×2 | entero; bate las alas por código |
| `hummingbird` | `hummingbird` | 32 | 2×2 | entero; bate las alas por código |
| `bat` | `bat` | 32 | 2×2 | entero; bate las alas por código |
| `bee` | `bee` y `bee-resting` | 32 | 2×2 | entero |
| `crow` | `crow` y `crow-perched` | 32 | 2×2 | entero; bate las alas por código |
| `goose` | `goose` | 20 | 2×2 | entero |
| `loon` | `loon` y `loon-diving` | 24 | 2×2 | entero |
| `swan` | `swan` | 16 | 2×2 | entero |
| `amazon_parrot` | `amazon-parrot-flying`, `amazon-parrot-perched` y `amazon-parrot-walking` | 16, 20 y 20 | 2×2 | entero; bate las alas por código |
| `blue_and_yellow_macaw` | `blue-and-yellow-macaw-flying`, `blue-and-yellow-macaw-perched` y `blue-and-yellow-macaw-preening` | 16 | 2×2 | entero; bate las alas por código |
| `hyacinth_macaw` | `hyacinth-macaw-flying`, `hyacinth-macaw-perched`, `hyacinth-macaw-preening` y `hyacinth-macaw-calling` | 16 | 2×2 | entero; bate las alas por código |
| `scarlet_macaw` | `scarlet-macaw-flying`, `scarlet-macaw-perched` y `scarlet-macaw-tail-sway` | 16 | 2×2 | entero; bate las alas por código |
| `toco_toucan` | `toco-toucan-flying`, `toco-toucan-perched` y `toco-toucan-feeding` | 16, 20 y 20 | 2×2 | entero; bate las alas por código |
| `capybara` | `capybara-walking`, `capybara-resting`, `capybara-swimming` y `capybara-diving` | 24 | 2×2 | entero; camina por código, a partir de la primera pose de `capybara-walking` |
| `giant_anteater` | `giant-anteater` | 16 | 1 | entero; camina, olfatea y come por código |
| `jaguar` | `jaguar` | 11 | 2×2 | entero, y 0,7 para los de lejos; camina por código |
| `maned_wolf` | `maned-wolf` | 11 | 2×2 | entero, y 0,7 para los de lejos; camina por código |
| `golden_lion_tamarin` | `golden-lion-tamarin` | 12 | 2×2 | entero; camina por código, a partir de la tercera pose, y se inclina al saltar |
| `sloth` | `sloth-climbing` y `sloth-sleeping` | 24 | 2×2 | entero; cuelga, con las manos en la primera fila |
| `anaconda` | `anaconda-swimming` y `anaconda-diving` | 16 | 2×2 | entero, cortado en la línea del agua de la primera pose de la inmersión; repta por código |
| `caiman` | `caiman-swimming`, `caiman-diving` y `caiman-basking` | 16 | 2×2 | entero |
| `pink_river_dolphin` | `pink-river-dolphin-surfacing`, `pink-river-dolphin-diving` y `pink-river-dolphin-jumping` | 16 | 2×2 | entero; salta por código (`arching`, en `leap.py`), desde la tercera pose |
| `blue_morpho` | `blue-morpho-flying` y `blue-morpho-resting` | 32 | 2×2 | entero |
| `snowshoe_hare` | `snowshoe-hare` | 16 | 2×2 | entero |
| `ermine` | `ermine` | 32 | 2×2 | entero |
| `cardinal` | `cardinal` y `cardinal-perched` | 32 | 2×1, 2×2 | entero; bate las alas por código |
| `snowy_owl` | `snowy-owl` y `snowy-owl-perched` | 16 | 2×1, 2×2 | entero; bate las alas por código |
| `moose` | `moose` | 16 | 1 | entero; camina, parpadea y baja la cabeza por código |
| `wolf` | `wolf` | 12 | 2×2 | entero; camina y parpadea por código |
| `bear` | `bear` | 12 | 2×2 | entero; camina y parpadea por código |
| `polar_bear` | `polar-bear` | 12 | 2×2 | entero; camina y parpadea por código |
| `dog` | `dog` | 16 | 2×2 | entero; camina, parpadea y respira por código |
| `cat` | `cat` | 24 | 2×2 | entero; camina y respira por código, y el naranja es el gris con otros colores |
| `penguin` | `penguin`, `penguin-sliding` | 16 | 2×2 | entero; los pies y el parpadeo son por código |
| `horse` | `horse` | 8 | 2×2 | entero; camina, parpadea y baja el cuello por código, y el negro y el blanco son el marrón con otros colores |
| `cow` | `cow` | 8 | 2×2 | entero; camina, parpadea y baja el cuello por código |
| `sheep` | `sheep` | 16 | 2×2 | entero; camina y parpadea por código |
| `pig` | `pig` | 16 | 2×2 | entero; camina y parpadea por código |
| `wild_boar` | `wild-boar` | 16 | 2×2 | entero; camina y parpadea por código |
| `chickens` | `hen`, `rooster-and-chicks` | 24, 20 | 2×2 | entero; la gallina, el gallo y el pollito caminan por código, y la gallina parpadea |
| `tiger` | `tiger` | 8 | 2×2 | entero; camina y parpadea por código, y el blanco es el naranja en otros colores |
| `lion` | `lion` | 8 | 2×2 | entero; camina y parpadea por código |
| `lioness` | `lioness` | 8 | 2×2 | entero; camina y parpadea por código |
| `elephant` | `elephant` | 8 | 2×2 | entero; camina y parpadea por código |
| `rhinoceros` | `rhinoceros` | 8 | 2×2 | entero; camina, parpadea y dobla el cuello por código |
| `hippopotamus` | `hippopotamus` | 8 | 2×2 | entero; camina, parpadea y dobla el cuello por código |
| `giraffe` | `giraffe` | 8 | 3×1 | entero; camina, parpadea y dobla el cuello por código |
| `zebra` | `zebra` | 8 | 2×2 | entero; camina, parpadea y dobla el cuello por código |
| `ostrich` | `ostrich` | 8 | 2×2 | entero; camina, parpadea y dobla el cuello por código |
| `flamingo` | `flamingo` | 12 | 2×2 | entero; camina, parpadea y dobla el cuello por código |
| `capuchin_monkey` | `capuchin-monkey` | 16 | 2×2 | entero; camina y parpadea por código |
| `chimpanzee` | `chimpanzee` | 8 | 2×2 | entero; camina y parpadea por código |
| `gorilla` | `gorilla` | 8 | 2×2 | entero; camina y parpadea por código |
| `orangutan` | `orangutan` | 8 | 2×2 | entero; camina y parpadea por código |
| `meerkat` | `meerkat` | 20 | 2×2 | entero; camina y parpadea por código |
| `kangaroo` | `kangaroo` | 8 | 2×2 | entero; salta y parpadea por código |
| `koala` | `koala` | 20 | 2×2 | entero; camina y parpadea por código |
| `panda` | `panda` | 12 | 2×2 | entero; camina como los osos, por código |
| `goat` | `goat` | 12 | 2×2 | entero; camina y parpadea por código, y las demás poses son las de la hoja |
| `billy_goat` | `billy-goat` | 12 | 2×2 | entero; camina y parpadea por código, y las demás poses son las de la hoja |
| `donkey` | `donkey` | 8 | 2×2 | entero; camina y parpadea por código, y las demás poses son las de la hoja |
| `camel` | `camel` | 8 | 2×2 | entero; camina y parpadea por código, con las dos patas del mismo lado juntas, y las demás poses son las de la hoja |
| `dromedary` | `dromedary` | 8 | 2×2 | entero; camina y parpadea por código, con las dos patas del mismo lado juntas, y las demás poses son las de la hoja |
| `leopard` | `leopard` | 8 | 2×2 | entero; camina y parpadea por código, y las demás poses son las de la hoja |
| `cheetah` | `cheetah` | 8 | 2×2 | entero; camina y parpadea por código, y las demás poses son las de la hoja |

## La imagen de un animal

`animals/crow/crow.png` tiene todas las poses del cuervo: una fila por movimiento, de izquierda a derecha. Las poses de una fila tienen el
mismo tamaño, y hay un píxel vacío entre dos poses y entre dos filas. `sheet`, en `animal.json`, dice cómo cortarla, de la fila de arriba
hacia abajo, y `convert.py` lo escribe solo:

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

Las poses se llaman `near-1`, `near-2` y así sucesivamente, y esos son los nombres que usa `drawings`, de `animal.json`.

## Caminatas hechas por código

El zorro, el jaguar, el aguará guazú, el oso hormiguero, el carpincho, el ciervo, el mapache, el tití león dorado, el alce, el lobo,
el perro y el gato tienen un solo dibujo para caminar. `walk.py` hace las 12 poses a partir de él: las patas retroceden en el suelo y se doblan en el aire, el cuerpo sube y baja un
cuadrado, y la cola se balancea. Los cuadrados solo cambian de lugar, así que nada se difumina, y el cuerpo es el mismo en todas las poses.
Un cuadrado nunca sobresale solo de una pata o de la cola, y los huecos mínimos entre dos patas que se cruzan se cierran. Lo que marques como
pata de adelante no debe tener cuadrados de la de atrás: caminarían junto con ella.

La versión de lejos es el mismo dibujo, reducido una vez y solo después puesto a caminar. Si cada pose se redujera sola, el animal temblaría.

Lo que necesita saber de un dibujo está en `walks.json`, en cuadrados desde la esquina superior izquierda:

| Campo | Qué dice |
|---|---|
| `gait` | `walk` (paso) para los lentos, `trot` (trote) para los ligeros, `pace` para quien mueve casi juntas las dos patas del mismo lado. Para dos patas, mira abajo |
| `legs` | Las cuatro patas. `near` son las de delante del cuerpo, `far` las de detrás |
| `cut` | Dónde está la pata: `[fila, desde, hasta]`, de esa fila hacia abajo hasta la siguiente |
| `like` | Una pata copiada de otra, para cuando el dibujo la esconde; `tones` la hace más oscura |
| `hip`, `joint`, `lean` | La columna de la que sale, cuántas filas dentro del cuerpo, y cuánto se adelanta el pie |
| `wide` | El ancho mínimo de las patas traseras y delanteras, del muslo hasta encima del pie; para dibujos de patas finas |
| `foot` | Cuántos cuadrados más ancho que la pata es el pie: 1, si no lo dice |
| `clear` | Lo que se borra debajo del cuerpo, para quitar las patas del dibujo: `[fila, desde, hasta]` |
| `tail` | Dónde empieza (`root`, y la fila en `from`), y cuánto se balancea |
| `poses` | Cuántas hay en un ciclo: 12, si no lo dice. |
| `reach`, `folds` | El largo del paso y cuánto se dobla la pata en el aire, frente a los de su andar: 0.7 y 0.5 para el koala |

`convert.py` muestra el `stride` para `animal.json`, para que los pies no resbalen. Con 12 poses, una `speed` cercana a 6 veces el
`stride` da más o menos un ciclo por segundo.

El dibujo sirve cuando las cuatro patas están separadas y rectas, y la cola no las toca. Para pedir uno:

```text
Abre [RUTA COMPLETA DE UNA HOJA APROBADA, como C:\...\drawings\jaguar\jaguar.png] y úsala solo como referencia de estilo. Dibuja [ANIMAL], una sola pose, de pie y quieto, de lado y mirando a la derecha.

PATAS: las cuatro en el suelo, rectas y separadas entre sí, con el fondo visible entre ellas. Muslos fuertes, y canillas de al menos 3 cuadrados de ancho. Las dos de detrás del cuerpo son más oscuras.
COLA: levantada, sin tocar las patas ni el suelo.
TAMAÑO: cerca de [ANCHO]×[ALTO] cuadrados. Como máximo 48 colores.
ESTILO: pixel art de 32 bits, con hasta seis tonos para cada parte del cuerpo, en manchas redondeadas de tres o más cuadrados. Cuadrados grandes y nítidos de exactamente [LADO]×[LADO] px, todos en la misma cuadrícula, cada uno de un solo color. Sin contorno, degradado, borde suavizado, brillo ni transparencia.
IMAGEN: 1536×1024, horizontal, con el fondo liso en magenta puro, #FF00FF. Sin suelo, hierba, sombra ni texto.

Guárdala en [RUTA COMPLETA, como C:\...\new\puma.png].
```

### Animales grandes y monos

Una pata grande que se inclina queda con el pie largo y el tobillo fino. Por eso `puppet.py` hace el andar
del elefante, del hipopótamo, de la jirafa, de los monos y del panda: corta cada pata del dibujo en huesos, y cada hueso
gira entero alrededor de su articulación. La pata es tan gruesa en el aire como en el suelo, con las marcas del dibujo. `cycle`, en
`walks.json`, es lo que elige este andar:

| Campo | Qué dice |
|---|---|
| `cycle`, `go` | Cuántos cuadrados avanza en un ciclo y cuántos en cada pose: 1, si no lo dice, y entonces hay una pose por cuadrado |
| `joints` | De cada pata: `[columna, fila]` de la cadera, la rodilla, el corvejón o la muñeca y el tobillo. La pata trasera de un mono no tiene corvejón |
| `thick` | De cada pata: cuánto va hacia cada lado en cada articulación |
| `cut`, `within` | De cada pata: `[fila, desde, hasta]`, dónde está debajo del cuerpo, y lo máximo que puede tomar dentro de él |
| `hold`, `rump` | De una pata de cerca: el cuerpo queda como está hasta la fila `hold`, y lo que está detrás de la columna `rump` va con la pata |
| `far`, `side` | Cuánto más adelante están las caderas de las patas de lejos que las de cerca; `side` vale para una sola pata |
| `down` | Qué parte del ciclo pasa el pie en el suelo |
| `moves` | De las patas traseras y de las delanteras: `lift`, la altura del pie; `rolls`, cuánto sube el talón antes de dejar el suelo, y desde cuándo; `hangs`, cuánto se dobla el pie en el aire |
| `broad`, `dim` | Patas más anchas que en el dibujo, y las de lejos más oscuras que en él |
| `hangs` | `true` cuando la cola cuelga junto a la pata trasera |
| `soft` | Desde qué fila, hacia abajo, desaparece el cuadrado suelto o que sobresale del borde de una pata |
| `flows` | El cuerpo va con el muslo y el hombro de cerca, más cuanto más cerca de ellos: la columna en la que termina el muslo, las del hombro, desde y hasta, y la columna desde la que nada se mueve |

`clear` y `tail` son los mismos de arriba.

### Los que llevan el muslo y el hombro con la pata

Con rayas, o con el muslo y el hombro a la vista, la pata que gira sola parece despegada del cuerpo. Por eso `stride.py` no corta ni pinta
nada: cada fila del dibujo se desliza, el muslo y el hombro van con la pata, y el flanco entre ellos se estira. Los pasos son los de
`puppet.py`, o los de un caballo con `"gait": "hoof"`. `slide`, en `walks.json`, es lo que elige este andar. Andan así
los grandes felinos, la cebra, el oso hormiguero, el tití león dorado, el lobo, el perro, el alce, el ciervo, el jabalí, el rinoceronte,
la cabra, el macho cabrío, el burro y los camellos:

| Campo | Qué dice |
|---|---|
| `slide` | `hind`: la fila en la que el muslo empieza a moverse y sus columnas, desde y hasta. `front`: lo mismo para el hombro, y la columna desde la que nada se mueve. `rump`: hasta qué fila la grupa se queda quieta con la cola. `most`: cuántos cuadrados van el muslo y el hombro hacia atrás y hacia adelante. `whole`: las patas, `hind` o `front`, cuyo hueso bajo el cuerpo nunca se estira |
| `side`, `tones` | En una pata de lejos, cuántos cuadrados está por delante de la de cerca, en lugar de `far`; y sus colores, como en `walk.py` |
| `paw` | La fila en la que empieza el pie: de ahí hacia abajo es una sola pieza |
| `hold` | De una pata de cerca: la fila en la que sale del cuerpo |
| `shade` | De una pata de lejos: hasta qué fila tiene encima la sombra del cuerpo |
| `ahead` | Cuánto más adelante que la cadera pisan los pies traseros (`hind`) y los delanteros (`front`), para que no se toquen |

`joints`, `cut`, `cycle`, `far`, `down`, `moves`, `clear` y `tail` son los mismos de arriba.

### Osos y pingüino

Los dos osos también andan con `puppet.py`, con `"gait": "prowl"`. Los tiempos son los de un oso pardo real, en video: la pata delantera pisa
justo después de la trasera del mismo lado. El cuerpo avanza un cuadrado en cada una de las 32 poses, así que `stride` es 2, y un `speed` de 21
es el paso del oso real.

El pingüino tiene dos patas. Su receta usa el cuerpo de los tres dibujos de la hoja y hace los pies por código.

### Animales con pezuñas

`hoof.py` hace lo mismo para el caballo, la vaca y otros parecidos, con `"gait": "hoof"` en `walks.json`. Las articulaciones salen de las fotos
de un caballo y de un buey caminando, de Muybridge, de 1887.

| Campo | Qué dice |
|---|---|
| `like` | de quién son los pasos: `horse` o `cow` |
| `rump`, `elbow`, `under` | las columnas de la grupa y del codo, y la fila donde termina la barriga |
| `hip`, `stifle`, `shoulder` | dónde empieza el muslo, a qué distancia queda la rodilla y dónde entra la pata delantera en el cuerpo |
| `wide` | el ancho de cada pata, de arriba hasta la pezuña |
| `straight` | 1 para una pata trasera recta como una columna, como la de la vaca; sin él, se nota el corvejón |
| `clear`, `paint` | las patas del dibujo que se quitan y la barriga que se pinta en su lugar |
| `inks`, `shades` | los colores de las patas y sus tonos, de atrás hacia delante de cada pata |
| `toe` | el largo de la pezuña en el aire: 2, si no lo dice |

### Aves que caminan, y canguros

También basta un dibujo, parado en las dos patas. Las patas tienen articulaciones y se pintan en cada pose, y el resto es el dibujo. La receta
es el mismo `walking(...)`, y `walks.json` tiene estos campos, en cuadrados:

| Campo | Qué dice |
|---|---|
| `gait` | `strut` para un ave, `bound` para un canguro |
| `hip` | De dónde salen las patas del cuerpo: `[columna, fila]` |
| `clear` | Lo que se borra debajo del cuerpo, para quitar las patas del dibujo: `[fila, desde, hasta]` |
| `inks` | Los colores. El ave tiene `leg`, `far` y, si son otros, `thigh`, `foot`, `far thigh` y `far foot`. |
| `shades` | Los tonos de la pata de cerca (`near`) y de la de lejos (`far`), de atrás hacia delante. El canguro tiene también los del pie, `near foot` y `far foot`, y `claw`, el color de los dedos |
| `wide`, `toes`, `neck` | Del ave: el ancho de la pata arriba, en el tobillo y en el pie; los dedos hacia delante y hacia atrás; y `from`, `base`, `head` y `nods`, para que la cabeza quede atrás y luego alcance al cuerpo |
| `bobs` | De un ave: 0 para la de patas cortas, para que el cuerpo no baje en cada paso |
| `bends`, `sole` | De un ave: cuánto se doblan las patas, 1.03 si no lo dice y 1.01 para las largas; y cuántas filas tiene el pie |
| `tail`, `foot`, `round`, `high` | Del canguro: la columna donde acaba la cola y empieza el cuerpo, el largo del pie, el grosor de la pata y la altura del salto |
| `rise`, `land`, `ahead` | Del canguro: cuántos cuadrados más alta queda la cadera al dejar el suelo y al caer, para que la pata se estire, y cuánto más adelante que la cadera queda el pie |
| `sole`, `trail`, `fold` | Del canguro: el grosor del pie en el talón, donde se doblan los dedos y en la punta; cuánto gira hacia atrás en el aire, en grados, y hasta qué parte del vuelo; y por dónde pasa el talón cuando la pata se dobla, en largos de la pata |
| `over` | Del canguro: por encima de esta fila la pata no cubre las marcas del dibujo |
| `poses` | Cuántas hay en un ciclo: 12 para un ave y 16 para un canguro, si no lo dice. 6 bastan para un pollito |

El `stride` del canguro es un salto entero. Dale `pauses` en `animal.json`, como `[0.05, 0.4]`, para que solo pare en el suelo.

### Un dibujo en otros colores

`dyed(poses, {'#7a4a2b': '#2b272c'})` da las mismas poses con algunos colores cambiados, como el gato naranja a partir del gris. Pide una hoja en
la que cada parte, como el pelaje y la crin, tenga colores propios.

## Aleteos hechos por código

Los guacamayos, el loro, el tucán, los búhos, la garza, el cuervo, el cardenal, el colibrí y el murciélago tienen dos dibujos para volar: con las alas
arriba y con las alas abajo. `wing.py` hace las poses intermedias: el cuerpo queda quieto, y el ala solo se acorta y se alarga desde el
hombro. Para acortarla deja fuera las mismas filas del ala entera, así que nada se difumina y las franjas siguen enteras.

En la receta, `flaps('owl')` hace 8 poses de la hoja `owl`, y `flaps('crow', 6)` hace 6, que bastan para los pequeños. El número es siempre
par, para que ninguna pose muestre el ala exactamente de lado, que parece un bloque recto. Lee la primera y la última pose de la hoja. Las
otras solo ayudan a separar el ala del cuerpo, y una hoja nueva no las necesita: pide solo las dos, una al lado de la otra, y usa `rows=1`.

Si el ala tiene el color del cuerpo, como en el guacamayo rojo, `like` nombra la hoja de otra ave con la misma forma, que muestra dónde está.

En `animal.json`, `going` lleva las poses de ida y de vuelta: 1, 2… 8, 7… 2. Con más poses, sube el `beat`, o baja el `stride`, para que el
ave no aletee más despacio.

La mariposa, la morfo azul, la libélula, la abeja, la luciérnaga y el martín pescador usan los dibujos de su hoja, tal como están. Lo que el
ave hace posada también viene de dibujos.

Para pedir las dos poses:

```text
Abre [RUTA COMPLETA DE UNA HOJA APROBADA, como C:\...\drawings\toco_toucan\toco-toucan-flying.png] y úsala solo como referencia de estilo. Dibuja [AVE] volando, de lado y mirando a la derecha, en dos poses, una al lado de la otra.

- Izquierda: las dos alas arriba.
- Derecha: las dos alas abajo.
Solo cambian las alas. La cabeza, el cuerpo y la cola son idénticos en las dos, cuadrito por cuadrito, y están en el mismo lugar de cada mitad.
ALAS: unidas al mismo punto de la espalda, abiertas hacia atrás, con la de detrás del cuerpo más oscura y asomando por delante de la otra.
TAMAÑO: cerca de [ANCHO]×[ALTO] cuadritos en cada pose. Como máximo 48 colores.
ESTILO: pixel art de 32 bits, con hasta seis tonos para cada parte del cuerpo, en manchas redondeadas de tres o más cuadrados. Cuadrados grandes y nítidos de exactamente [LADO]×[LADO] px, todos en la misma cuadrícula, cada uno de un solo color. Sin contorno, degradado, borde suavizado, brillo ni transparencia.
IMAGEN: 1536×1024, horizontal, con todo el fondo liso en magenta puro, #FF00FF. Sin cielo, nubes, sombra ni texto.

Guárdala en [RUTA COMPLETA, como C:\...\new\halcon.png].
```

## Una serpiente que repta por código

`slither.py` hace las 18 poses de la anaconda en tierra a partir de su hoja nadando. Quita las ondas del cuerpo, lo que da los colores de cada
columna, y las vuelve a poner un cuadrado más adelante en cada pose. La cabeza es la misma en todas, y la cola termina en punta.

En `animal.json`, `stride` es 2, porque en cada paso se muestran dos poses: las curvas quedan quietas en el suelo, y el cuerpo pasa por ellas.

## Un monstruo que nada por código

`monster.py` mueve a Nessie a partir de cuatro dibujos: con el cuello bajo, con el cuello en alto, mirando atrás y la cola con el arco del lomo. Las
jorobas ruedan una tras otra, el cuello sale del agua poco a poco, y en la inmersión pasan el lomo y luego la cola. Las partes van separadas
por columnas vacías en la hoja, y todas terminan en la línea del agua.

## Cómo usar el conversor

Necesita Python 3.9 o posterior y Pillow (`pip install pillow`). En la carpeta `scripts`:

- `python convert.py` crea las imágenes de todos los animales.
- `python convert.py fox frog` crea solo las de esos.
- `python convert.py --new` crea las de las hojas que están en `new`, sin tocar `animals`.
- `python convert.py --to CARPETA` escribe en otra carpeta, sin tocar `animals`.

Para cambiar el tamaño de un animal, cambia `half`, `fewer` o `scaled` en su receta, en `convert.py`.

## Editar un dibujo a mano

- **En la hoja:** pinta cuadrados enteros, del lado indicado en la tabla, con lápiz y sin suavizado, porque solo se lee el centro de cada
  uno. Después ejecuta `convert.py` e `install.py`.
- **En la imagen:** un píxel es un cuadrado de la escena, y todas las poses están una al lado de la otra. Es lo mejor para los animales
  reducidos, pero ejecutar `convert.py` para el mismo animal borra la edición. No muevas una pose ni pintes el píxel vacío entre dos: lo que
  queda fuera de su lugar se recorta. Para agrandar una pose, cambia también su `size`.

## Estilo visual

Todos los animales deben parecer dibujados por la misma persona. Las hojas aprobadas siguen estas reglas:

| Qué | Regla |
|---|---|
| Hoja | 1536×1024, fondo liso `#FF00FF`, y nada de magenta en el animal |
| Cuadrados | Todos del mismo tamaño y en la misma cuadrícula, cada uno de un solo color |
| Colores | 32 bits: hasta 48 por animal y hasta seis tonos para cada parte del cuerpo, en manchas redondeadas de tres o más cuadrados. Los animales antiguos tienen de 5 a 16 |
| Luz | Suave, desde arriba, con los tonos oscuros bajo el cuerpo |
| Bordes | Sin contorno negro, degradado, suavizado, brillo ni transparencia |
| Dirección | De lado, mirando a la derecha; Gock lo refleja cuando va a la izquierda |
| Poses | El mismo animal en todas: tamaño, colores y cuerpo no cambian, solo las partes que se mueven |
| Alrededor | Nada: sin suelo, agua, sombra, texto, marco ni líneas de cuadrícula |

Los animales que nadan terminan en una línea recta, a la altura del agua, sin las patas. Los que vuelan mantienen el cuerpo quieto, y solo
cambian las alas.

**Tamaño.** Pide el animal con la cantidad de cuadrados que tendrá en la escena. Una hoja con más cuadrados hay que reducirla, y los
animales pequeños se vuelven un borrón. Compara con los que ya están listos, en cuadrados:

| Animal | Tamaño | Animal | Tamaño |
|---|---|---|---|
| Luciérnaga | 7×7 | Conejo sentado | 20×23 |
| Mariposa | 9×7 | Pato | 25×16 |
| Rana sentada | 14×10 | Tortuga | 29×8 |
| Ardilla sentada | 15×11 | Zorro | 37×21 |
| Abeja | 6×5 | Ciervo | 38×25 |

Después elige el lado del cuadrado, para una hoja con 2×2 poses:

| Animal de hasta | Lado |
|---|---|
| 20×13 cuadrados | 32 |
| 28×18 cuadrados | 24 |
| 34×23 cuadrados | 20 |
| 42×28 cuadrados | 16 |
| 60×38 cuadrados | 12 |
| 92×60 cuadrados | 8 |

### Prompt

Indica la ruta completa de una hoja aprobada de un animal parecido, como `drawings/fox/fox.png`, y reemplaza lo que está entre corchetes.

```text
Abre [RUTA COMPLETA DE LA HOJA APROBADA] y úsala solo como referencia de estilo: mismo tipo de cuadrado, de sombra y de detalle. Dibuja [ANIMAL].

POSES (2 columnas y 2 filas, todas mirando a la derecha, el mismo animal en las cuatro, con el mismo tamaño y los mismos colores)
- Arriba a la izquierda: [POSE 1]
- Arriba a la derecha: [POSE 2]
- Abajo a la izquierda: [POSE 3]
- Abajo a la derecha: [POSE 4]
Solo cambian las partes que se mueven. El resto del cuerpo es idéntico, cuadrado por cuadrado.

TAMAÑO: unos [ANCHO]×[ALTO] cuadrados en cada pose.

COLORES: [COLORES, por ejemplo: pelaje rojo #ed3f26, sombra #bc171d, pecho #fddfbc, patas oscuras #75111e]. Como máximo 48 colores en total.

ESTILO: pixel art de 32 bits, con hasta seis tonos para cada parte del cuerpo, en manchas redondeadas de tres o más cuadrados. Cuadrados grandes y nítidos de exactamente [LADO]×[LADO] px, todos del mismo tamaño y en la misma cuadrícula, cada uno de un solo color. Luz suave desde arriba, más oscuro bajo el cuerpo. Sin contorno negro, degradado, bordes suavizados, brillo ni transparencia.

IMAGEN: 1536×1024, horizontal. Fondo todo liso en magenta puro, #FF00FF, y nada de magenta en el animal. Cada pose entera y separada de las otras.

NO INCLUIR: suelo, hierba, agua, sombra en el suelo, texto, marco, líneas de cuadrícula.
```

### Antes de aprobar

- Los cuadrados son exactos. Si no lo son, el conversor toma colores equivocados.
- El cuerpo es el mismo en todas las poses. Si no lo es, el animal tiembla al moverse.
- El tamaño es correcto al lado de los otros en la escena.

Una parte la comprueba un programa, que dice `OK` o qué está mal: `python check.py ../new/horse.png 8 2x2 64x48`, con el lado de los cuadrados,
las columnas y filas de poses, y el máximo de cuadrados de una pose.

Si algo de esto falla, pide la hoja otra vez, diciendo qué está mal, en lugar de arreglarlo en la receta.

## Aprobar una hoja nueva

1. Guarda la hoja en `new`. Para rehacer un animal, usa el nombre de su hoja actual, como `fox.png`.
2. Ejecuta `python convert.py --new`. Las imágenes van a `new/preview`, que se rehace cada vez. Si el animal usa dos hojas y solo una está en
   `new`, la otra viene de `drawings`.
3. Si quedaron bien, mueve la hoja a la carpeta del animal en `drawings`, en lugar de la antigua, y ejecuta `python convert.py fox` para actualizar `animals`.

Un animal rehecho solo aprovecha la receta actual si el lado del cuadrado y las poses son los mismos.

## Añadir un animal

1. Guarda su hoja, hecha en el estilo visual de arriba, en `new`.
2. Añade el lado de sus cuadrados a `SIZE`, en `tools.py`.
3. Escribe su receta en `convert.py`, y añádela a la lista `RECIPES`. Si camina en cuatro patas, basta un dibujo: mira "Caminatas hechas por código". Si vuela, bastan dos: mira "Aleteos hechos por código".
4. Aprueba la hoja, como se explica arriba.
5. `convert.py` empieza su `animal.json`, en su carpeta de `animals`, con el `sheet`. Escribe el resto, partiendo del de un animal parecido.

## Cómo obtiene Gock los animales

En Preferencias → Fondos de pantalla → Dinámicos, **Actualizar animales** lee `animals` en la rama `main` de este repositorio. Descarga solo
los animales que cambiaron desde la última vez, y deja la escena como está si alguno tiene un error.

`scenes`, en `animal.json`, tiene las carpetas de las escenas que reciben el animal, como `"scenes": ["whispering-lake"]`. Un animal con la lista vacía está listo y espera su escena: no va a ninguna.

Para probar los animales antes de publicarlos, pon en `GOCK_SPRITES_DIR` la ruta completa de tu clon y vuelve a abrir Gock. Entonces lee
de ahí.

## Llevar animales a una escena

En la carpeta `scripts`, `python install.py CARPETA-DE-LA-ESCENA fox frog` copia la imagen de cada uno y añade los animales al `animals.json` de la
escena. Si la escena ya tiene un animal, se reemplaza.

Después, en ese `animals.json`, rehaz `places`: los caminos y las áreas son de Whispering Lake, y cada paisaje tiene los suyos. Revisa
también `weathers` y `chance`.

`chance` es en %, por estación y hora del día. Lo que no está escrito es 0, y un solo número vale para toda la estación, o para el año:

```json
"chance": {
  "spring": {
    "sunrise": 45,
    "sunset": 40
  },
  "summer": 20
}
```

`kinds` tiene las variaciones de un animal, como el pato blanco: cada una tiene su `chance` y sus poses, `flock` para cuántos a la vez,
y `needs` para quien solo viene con otro, como los patitos con un pato: van en fila detrás, en el agua o en tierra. Una de ellas no lleva `chance`, y toma lo que sobra.

El mismo animal puede moverse de más de una forma. `moves` es cómo va en todos sus lugares, y un lugar puede tener el suyo, con las
imágenes que le corresponden. Este camina por la orilla y nada en el lago:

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

Un dibujo que ningún lugar usa nunca aparece. Los movimientos son `fly`, `swim`, `drift`, `jump`, `visit`, `flit`, `dive`, `plunge`, `slide`, `row` y `float`. Un
lugar con `moves` empieza de cero: salvo `speed` y `flock`, no toma nada del animal.

`slide` es para el lago helado, como el pingüino: entra caminando, se tira de barriga, se desliza, se levanta y se queda un rato (`pauses`). Solo
viene en las estaciones que el `manifest.gockscene` de la escena lista en `frozen`. Su dibujo puede tener `diving`, para cuando se tira; `sliding`,
cuya última pose es la de cuando se empuja; y `rising`, para cuando se levanta.

`row` es para una barca con alguien dentro, como la canoa: cruza el lago de un lado a otro y descansa de vez en cuando (`stay`). Sus poses son
una palada completa, desde que la pala entra en el agua, y descansa con la pala en el aire, hacia los tres cuartos de ellas. Los colores de
`lights` son su farol, que queda encendido, y `glow` es el color de su luz en la barca y en el agua.

`float` es para un globo, a lo lejos, sobre las colinas: va hacia donde sopla el viento, de una punta del `path` a la otra, baja poco a poco y
enciende la llama para subir. `going` es el dibujo con la llama apagada, y `rising` son las poses de la llama, con sus colores en `lights`. Pasa por
detrás de los árboles y las montañas, y no viene con viento fuerte.

Los del agua (`swim`, `drift`, `jump`, `dive`, `plunge`, `slide` y `row`) no llevan `path`: andan por todo el lago, cada vez por un camino. Para que se queden en una
parte, dale al lugar un `shape`. Cuanto más lejos, más pequeños los pinta Gock, así que basta un dibujo: hazlo para el medio del lago. El que
nada da la vuelta en la orilla hasta encontrar una salida; lo que flota se hunde allí.

Las salidas son los lados de la imagen adonde llega el agua. Donde sigue detrás de algo, como un tronco, dilo en el
`manifest.gockscene` de la escena, dentro de `map`, con una línea que nadie ve:

```json
"openings": [
  {
    "name": "behind the near tree",
    "from": [20, 231],
    "to": [20, 262]
  }
]
```

El que visita la orilla puede irse por el agua, como la rana: dale al lugar un `leap`, el punto del agua adonde salta, como
`"leap": [176, 305]`. Sin eso, vuelve por su camino.

Si un animal queda demasiado grande o pequeño allí, da a ese lugar un `scale`, de 0.67 a 1.5:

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

Gock pinta la misma imagen con cuadritos más pequeños o más grandes, y la velocidad la acompaña. No hace falta convertir la hoja otra
vez. Los cuadritos se redondean a píxeles enteros de cada monitor: 0.75 sale al 67% en Full HD y al 75% en 2560×1440. Para un tamaño
fuera de ese rango, pide una hoja nueva.

Nessie (`nessie`) es solo del pack del Lago Ness.
