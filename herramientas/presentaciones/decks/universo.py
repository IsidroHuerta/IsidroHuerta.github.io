# Una historia del universo — Isidro Huerta (original en SlideShare, 15 láminas)
# Estilo: carta estelar. Fondo de cielo nocturno con estrellas finas, líneas de tiempo doradas
# y un diagrama de especies que se repite en cada lámina, como la ruta de vuelo en "Planes".
# Correcciones: la Luna tiene unos 4,460 millones de años (3,900 millones es la edad de sus rocas más
# estudiadas); Homo habilis vivió "hace 1.9 millones", no "1,900 millones"; Homo erectus vivió de hace
# 1.9 millones hasta hace unos 110 mil años (el original repetía las cifras de Homo habilis).
IMG = '/img/presentaciones/'
DECK = {
  'slug': 'una-historia-del-universo',
  'titulo': 'Una historia del universo',
  'categoria': 'Perspectiva',
  'idioma': 'en español',
  'clase': 'deck-cosmos',
  'resumen': 'La edad de la Tierra, la de la Luna, el futuro del Sol y cuánto tiempo habitó el planeta cada especie que nos antecedió. Una historia larga, muy corta, que Isidro cuenta para ganar perspectiva y recordar que todos tenemos el derecho a existir y el deber de coexistir.',
  'especies': [
    {'corto': 'Australopithecus', 'nombre': '<em>Australopithecus afarensis</em>', 'grupo': 'Homínidos', 'desde': 3.85, 'hasta': 2.95, 'dur': '900 mil años', 'rango': 'De hace 3.85 millones de años hasta hace 2.95 millones de años.'},
    {'corto': 'Homo habilis', 'nombre': '<em>Homo habilis</em>', 'grupo': 'Género Homo', 'desde': 1.9, 'hasta': 1.6, 'dur': '300 mil años', 'rango': 'De hace 1.9 millones de años hasta hace 1.6 millones de años.'},
    {'corto': 'Homo erectus', 'nombre': '<em>Homo erectus</em>', 'grupo': 'Género Homo', 'desde': 1.9, 'hasta': .11, 'dur': '1.8 millones de años', 'rango': 'De hace 1.9 millones de años hasta hace unos 110 mil años.'},
    {'corto': 'Neandertal', 'nombre': 'El Neandertal', 'grupo': 'Género Homo', 'desde': .23, 'hasta': .028, 'dur': '202 mil años', 'rango': 'De hace 230 mil años hasta hace 28 mil años.'},
    {'corto': 'Homo sapiens', 'nombre': '<em>Homo sapiens</em>', 'grupo': 'Nosotros', 'desde': .195, 'hasta': 0, 'dur': '195 mil años', 'rango': 'Desde hace 195 mil años hasta hoy. Y contando.', 'd': True},
    {'corto': 'Mamut', 'nombre': 'El mamut', 'grupo': 'Megafauna', 'desde': 4.8, 'hasta': .0037, 'dur': '4.8 millones de años', 'rango': 'De hace 4.8 millones de años hasta hace unos 3,700 años.'},
  ],
  'laminas': [
    {'tipo': 'fotoportada', 'img': IMG + 'uni-tierra.jpg', 'titulo': 'Una historia larga, <em>muy corta</em>, del universo', 'texto': 'De la Tierra a nosotros, en millones de años'},
    {'tipo': 'dato', 'etiqueta': 'La edad de la Tierra', 'dato': '4,470,000,000', 'titulo': '4 mil 470 millones de años'},
    {'tipo': 'dato', 'etiqueta': 'La edad de la Luna', 'dato': '≈ 4,460,000,000', 'titulo': 'Unos 4 mil 460 millones de años',
     'texto': 'Sus rocas más estudiadas tienen unos 3,900 millones de años: guardan la huella del gran bombardeo de asteroides.'},
    {'tipo': 'linea', 'etiqueta': 'Lo que viene', 'titulo': 'El Sol también tiene su historia', 'escala': ['Hoy', 'En 5 mil millones de años'],
     'marcas': [
       {'a': 20, 't': '1,000 millones', 's': 'El Sol se expandirá y calentará con más fuerza'},
       {'a': 28, 't': '1,400 millones', 's': 'Los océanos se habrán evaporado', 'abajo': True},
       {'a': 100, 't': '5,000 millones', 's': 'El Sol dejará de existir como lo conocemos', 'd': True},
     ]},
    {'tipo': 'fotodato', 'img': IMG + 'uni-fosil.jpg', 'etiqueta': 'Los dinosaurios', 'dato': '135 millones de años',
     'titulo': 'Los dinosaurios', 'texto': 'Desde hace 200 millones de años hasta hace 65 millones de años.'},
    {'tipo': 'linea', 'etiqueta': 'Muy corta', 'titulo': 'Si la historia de la Tierra cupiera en un día, llegamos a las 23:59:56',
     'texto': 'Los dinosaurios aparecen a las 22:56 y se van a las 23:39. El ser humano llega en los últimos cuatro segundos.',
     'escala': ['00:00 · se forma la Tierra', 'Medianoche · hoy'],
     'marcas': [
       {'a': 0.2, 't': '00:03', 's': 'Se forma la Luna', 'abajo': True},
       {'a': 95.5, 'b': 98.55, 't': '22:56 a 23:39', 's': 'Dinosaurios'},
       {'a': 100, 't': '23:59:56', 's': '<em>Homo sapiens</em>', 'd': True, 'abajo': True},
     ]},
    {'tipo': 'especie', 'i': 0},
    {'tipo': 'especie', 'i': 1},
    {'tipo': 'especie', 'i': 2},
    {'tipo': 'especie', 'i': 3},
    {'tipo': 'especie', 'i': 4},
    {'tipo': 'especie', 'i': 5},
    {'tipo': 'especies', 'etiqueta': 'Últimos 5 millones de años', 'titulo': 'En esta historia, apenas acabamos de llegar.',
     'texto': 'Cada especie tuvo su tiempo en la Tierra. El nuestro empezó hace muy poco.'},
    {'tipo': 'idea', 'etiqueta': 'Coexistir',
     'titulo': 'Todos tenemos <em>el derecho</em> a existir y <em>el deber</em> de coexistir… con otras especies.',
     'texto': 'Y aquellos con libre albedrío, con una mejor perspectiva cada vez. — Isidro Huerta'},
    {'tipo': 'cierre', 'img': IMG + 'uni-sabana.jpg', 'titulo': 'Esta historia continúa…', 'texto': 'Isidro Huerta'},
  ],
}
