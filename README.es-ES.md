# Sprites

[English](README.md) | [Português](README.pt-BR.md) | **Español**

Los animales de los fondos de pantalla dinámicos de Gock, y el conversor que transforma las hojas dibujadas por ChatGPT en las sprite sheets que usa la escena.

| Carpeta | Qué contiene |
|---|---|
| `drawings` | Las hojas aprobadas, como las dibujó ChatGPT, con el fondo magenta. Una carpeta por animal |
| `scripts` | Los programas que transforman las hojas en las sprite sheets finales y llevan los animales a una escena |
| `animals` | Los animales listos para Gock. Una carpeta por animal: su imagen, con todas las poses, y el `animal.json`, que dice cómo se mueve, cuándo viene y con qué probabilidad |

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
| `fish` | `fish-silver-and-koi`, `fish-trout-and-perch` y `salmon` | 28, 28, 24 | 3×2, 3×2, 3×1 | entero |
| `ducks` | `ducks` y `rare-ducks` | 24 | 2×2 | entero, y uno menor para lejos; el pato blanco es el mismo dibujo con otros colores |
| `rabbit` | `rabbit` | 20 | 2×2 | entero, y uno menor para lejos; el conejo blanco es el mismo dibujo con otros colores |
| `squirrel` | `squirrel` | 32 | 2×2 | entero |
| `adrift` | `bottle-and-boat` | 32 | 2×2 | entero |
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
| `pink_river_dolphin` | `pink-river-dolphin-surfacing`, `pink-river-dolphin-diving` y `pink-river-dolphin-jumping` | 16 | 2×2 | entero |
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
| `gait` | `walk` (paso) para los lentos, `trot` (trote) para los ligeros |
| `legs` | Las cuatro patas. `near` son las de delante del cuerpo, `far` las de detrás |
| `cut` | Dónde está la pata: `[fila, desde, hasta]`, de esa fila hacia abajo hasta la siguiente |
| `like` | Una pata copiada de otra, para cuando el dibujo la esconde; `tones` la hace más oscura |
| `hip`, `joint`, `lean` | La columna de la que sale, cuántas filas dentro del cuerpo, y cuánto se adelanta el pie |
| `wide` | El ancho mínimo de las patas traseras y delanteras, del muslo hasta encima del pie; para dibujos de patas finas |
| `foot` | Cuántos cuadrados más ancho que la pata es el pie: 1, si no lo dice |
| `clear` | Lo que se borra debajo del cuerpo, para quitar las patas del dibujo: `[fila, desde, hasta]` |
| `tail` | Dónde empieza (`root`, y la fila en `from`), y cuánto se balancea |

`convert.py` muestra el `stride` para `animal.json`, para que los pies no resbalen. Una `speed` cercana a 6 veces el `stride` da más o menos
un ciclo por segundo.

El dibujo sirve cuando las cuatro patas están separadas y rectas, y la cola no las toca. Para pedir uno:

```text
Abre [RUTA COMPLETA DE UNA HOJA APROBADA, como C:\...\drawings\jaguar\jaguar.png] y úsala solo como referencia de estilo. Dibuja [ANIMAL], una sola pose, de pie y quieto, de lado y mirando a la derecha.

PATAS: las cuatro en el suelo, rectas y separadas entre sí, con el fondo visible entre ellas. Muslos fuertes, y canillas de al menos 3 cuadrados de ancho. Las dos de detrás del cuerpo son más oscuras.
COLA: levantada, sin tocar las patas ni el suelo.
TAMAÑO: cerca de [ANCHO]×[ALTO] cuadrados. Como máximo 14 colores.
ESTILO: pixel art de 16 bits. Cuadrados grandes y nítidos de exactamente [LADO]×[LADO] px, todos en la misma cuadrícula, cada uno de un solo color. Sin contorno, degradado, borde suavizado, brillo ni transparencia.
IMAGEN: 1536×1024, horizontal, con el fondo liso en magenta puro, #FF00FF. Sin suelo, hierba, sombra ni texto.

Guárdala en [RUTA COMPLETA, como C:\...\new\puma.png].
```

### Osos y pingüino

`prowl.py` hace las 32 poses del andar de los dos osos. Las patas tienen articulaciones y se pintan en cada pose, con los colores que da la
receta; el resto es el dibujo. Los tiempos son los de un oso pardo real, en video: la pata delantera pisa justo después de la trasera del mismo
lado, y la cadera, los hombros y la cabeza bajan cada uno a su tiempo. El cuerpo avanza un cuadrado por pose, así que `stride` es 2, y un
`speed` de 21 es el paso del oso real.

El pingüino tiene dos patas. Su receta usa el cuerpo de los tres dibujos de la hoja y hace los pies por código.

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
TAMAÑO: cerca de [ANCHO]×[ALTO] cuadritos en cada pose. Como máximo 12 colores.
ESTILO: pixel art de 16 bits. Cuadrados grandes y nítidos de exactamente [LADO]×[LADO] px, todos en la misma cuadrícula, cada uno de un solo color. Sin contorno, degradado, borde suavizado, brillo ni transparencia.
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
| Colores | De 5 a 16 por animal: dos o tres tonos para cada parte del cuerpo |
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

COLORES: [COLORES, por ejemplo: pelaje rojo #ed3f26, sombra #bc171d, pecho #fddfbc, patas oscuras #75111e]. Como máximo 12 colores en total.

ESTILO: pixel art de 16 bits. Cuadrados grandes y nítidos de exactamente [LADO]×[LADO] px, todos del mismo tamaño y en la misma cuadrícula, cada uno de un solo color. Luz suave desde arriba, más oscuro bajo el cuerpo. Sin contorno negro, degradado, bordes suavizados, brillo ni transparencia.

IMAGEN: 1536×1024, horizontal. Fondo todo liso en magenta puro, #FF00FF, y nada de magenta en el animal. Cada pose entera y separada de las otras.

NO INCLUIR: suelo, hierba, agua, sombra en el suelo, texto, marco, líneas de cuadrícula.
```

### Antes de aprobar

- Los cuadrados son exactos. Si no lo son, el conversor toma colores equivocados.
- El cuerpo es el mismo en todas las poses. Si no lo es, el animal tiembla al moverse.
- El tamaño es correcto al lado de los otros en la escena.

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

`scenes`, en `animal.json`, tiene las carpetas de las escenas que reciben el animal, como `"scenes": ["whispering-lake"]`.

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
y `needs` para quien solo viene con otro, como los patitos con un pato. Una de ellas no lleva `chance`, y toma lo que sobra.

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

Un dibujo que ningún lugar usa nunca aparece. Los movimientos son `fly`, `swim`, `drift`, `jump`, `visit`, `flit`, `dive`, `plunge` y `slide`. Un
lugar con `moves` empieza de cero: salvo `speed` y `flock`, no toma nada del animal.

`slide` es para el lago helado, como el pingüino: entra caminando, se tira de barriga, se desliza, se levanta y se queda un rato (`pauses`). Solo
viene en las estaciones que el `manifest.gockscene` de la escena lista en `frozen`. Su dibujo puede tener `diving`, para cuando se tira; `sliding`,
cuya última pose es la de cuando se empuja; y `rising`, para cuando se levanta.

Los del agua (`swim`, `drift`, `jump`, `dive`, `plunge` y `slide`) no llevan `path`: andan por todo el lago, cada vez por un camino. Para que se queden en una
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
