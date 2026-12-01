# Compounding (crecimiento compuesto) — Isidro Huerta (original en SlideShare, 9 láminas)
# Estilo: papel milimétrico de libro contable, curva exponencial dorada, el nautilo como espiral que crece sobre sí misma.
# Corrección: el original dice "12,833,055,803,133,500 km"; esa cifra está en milímetros (≈ 12,833 millones de km).
IMG = '/img/presentaciones/'
DECK = {
  'slug': 'crecimiento-compuesto',
  'titulo': 'Crecimiento compuesto',
  'categoria': 'Liderazgo',
  'idioma': 'en español',
  'clase': 'deck-compuesto',
  'resumen': 'Un gusano de 10 mm que crece solo 10 % al día: ¿cuánto medirá en un año? Un ejercicio de Isidro sobre el poder del crecimiento compuesto y por qué la intuición se queda corta frente a lo que crece sobre sí mismo.',
  'laminas': [
    {'tipo': 'fotoportada', 'img': IMG + 'comp-nautilo.jpg', 'titulo': 'Crecimiento compuesto', 'texto': 'Lo que crece un poco cada día, sobre lo que ya creció'},
    {'tipo': 'idea', 'etiqueta': 'Un artículo', 'titulo': 'Hace tiempo encontré un artículo en una revista sudafricana que empezaba con una pregunta.'},
    {'tipo': 'pregunta', 'etiqueta': 'La pregunta',
     'titulo': 'Tienes un gusano que mide 10 mm de largo y crece solo el 10 % de su longitud cada día. ¿Cuánto medirá después de 365 días?',
     'texto': 'No uses calculadora.'},
    {'tipo': 'dato', 'etiqueta': 'Sin crecimiento compuesto', 'dato': '37.5 cm',
     'titulo': 'Si creciera solo 1 mm al día', 'texto': 'El primer día el gusano crece 1 mm. Si cada día creciera ese mismo milímetro, después de 365 días mediría 375 mm.'},
    {'tipo': 'idea', 'etiqueta': 'La intuición', 'titulo': 'Las respuestas basadas en la intuición van desde metros hasta kilómetros.',
     'texto': 'La respuesta es muy difícil de adivinar intuitivamente…'},
    {'tipo': 'curva', 'etiqueta': 'Lineal contra compuesto', 'titulo': 'Lo que crece sobre lo que ya creció',
     'texto': 'Con 1 mm diario, la línea apenas se mueve. Con 10 % diario sobre lo acumulado, la curva despega al final.',
     'lineal': '375 mm', 'compuesto': '12,833,055,803,133,500 mm'},
    {'tipo': 'dato', 'etiqueta': 'Con crecimiento compuesto', 'dato': '12,833,055,803,133,500 mm',
     'titulo': 'Doce mil ochocientos treinta y tres billones de milímetros', 'texto': 'Es decir, unos 12,833 millones de kilómetros.'},
    {'tipo': 'fotodato', 'img': IMG + 'comp-pluton.jpg', 'etiqueta': 'Para dimensionarlo', 'dato': '≈ 11,800 millones de km',
     'titulo': 'Del Sol a Plutón', 'texto': 'Más que la distancia de nuestro Sol a Plutón, ida y vuelta.'},
    {'tipo': 'cierre', 'img': IMG + 'comp-pluton.jpg', 'titulo': 'Un poco cada día, sobre lo que ya construiste.', 'texto': 'Isidro Huerta'},
  ],
}
