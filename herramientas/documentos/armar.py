"""Arma los documentos (docs/<slug>.json) a partir del texto original de SlideShare (fuentes/*.txt).
El texto NO se reescribe: cada bloque toma párrafos tal cual del original; solo se decide su forma
(párrafo, cita, lista, tabla…). verificar() comprueba que el texto publicado es idéntico al original.
Uso: python3 -I armar.py <carpeta herramientas/documentos>"""
import json, os, re, sys

BASE = sys.argv[1]


# Errores de dedo del original, corregidos con autorización. Solo ortografía y puntuación;
# se aplican igual al texto publicado y al original, así la verificación sigue siendo exacta.
CORRECCIONES = {
    'actitud-positiva-32924185': [('hacer par lograr', 'hacer para lograr'), ('Primero pasos', 'Primeros pasos'), ('misión ,', 'misión,'), ('es…amor', 'es… amor')],
    'comunicacin-no-verbal-en-una-entrevista': [('los hacer en forma', 'los hace en forma'), ('cuello,,', 'cuello,'), ('dedos ,', 'dedos,')],
    'cuntas-inteligencias-hay': [('Orientación von mapas', 'Orientación con mapas'), ('En este estrado', 'En este estado'), ('interpretación,recordar', 'interpretación, recordar'),
                                 ('deportes,habilidades', 'deportes, habilidades'), ('en si con los', 'en sí con los'), ('que si se podían', 'que sí se podían')],
    'el-botn-azl': [('terminado , ya', 'terminado, ya')],
    'el-factor-jarrito-de-tlaquepaqu-e': [('El continuó', 'Él continuó'), ('está consiente', 'está consciente'), ('“Porqué me preguntas', '“Por qué me preguntas'), ('una atmosfera', 'una atmósfera'),
                                          ('sobretodo la', 'sobre todo la'), ('3.- el ejecutivo', '3.- El ejecutivo'), ('para poder recibir un buen servicio.', 'para poder recibir un buen servicio?')],
    'empoderamiento-32818528': [('más esplendida', 'más espléndida')],
    'te-vendes-o-te-dejas-comprar': [('¿Te Vendes', '¿Te vendes'), ('nuestro movimientos', 'nuestros movimientos')],
}


def corrige(nombre, t):
    for a, b in CORRECCIONES.get(nombre, []):
        t = t.replace(a, b)
    return t


def fuente(nombre):
    pars = {}
    for linea in open(os.path.join(BASE, 'fuentes', nombre + '.txt'), encoding='utf-8'):
        n, t = linea.rstrip('\n').split('| ', 1)
        pars[int(n)] = corrige(nombre, t)
    return pars


def corta(t, en):
    i = t.index(en)
    return t[:i].rstrip(), t[i:]


DOCS = []

# ---------------------------------------------------------------- Actitud positiva
P = fuente('actitud-positiva-32924185')
DOCS.append({
  'slug': 'actitud-positiva', 'titulo': 'Actitud positiva', 'subtitulo': '', 'tema': 'Bienestar', 'img': 'doc-actitud.jpg', 'paginas': 2,
  'origen': 'https://es.slideshare.net/slideshow/actitud-positiva-32924185/32924185',
  'bloques': [
    ['p', P[0]], ['destacado', P[1]], ['pregunta', P[2]], ['p', P[3]], ['p', P[4]], ['p', P[5]], ['p', P[6]], ['p', P[7]],
    ['subtitulo', P[8]],
    ['pasos', [list(corta(P[9], '(')), [P[10], ''], [P[11], ''], [P[12], '']]],
    ['p', P[13]], ['destacado', P[14]], ['p', P[15]], ['p', P[16]],
    ['diagrama', 'Actitud Positiva', ['Iniciativa', 'Creatividad', 'Enfoque de beneficio de largo plazo', 'Objetividad', 'Reto y Área de oportunidad para crecer', 'Proactividad']],
    ['p', P[22]], ['cierre', P[23]], ['firma', P[24]],
  ]})

# ---------------------------------------------------------------- Comunicación no verbal
P = fuente('comunicacin-no-verbal-en-una-entrevista')
a, b = corta(P[3], 'Autor:')
DOCS.append({
  'slug': 'comunicacion-no-verbal-en-una-entrevista', 'titulo': 'Comunicación no verbal', 'subtitulo': 'En una entrevista de trabajo.', 'tema': 'Imagen', 'img': 'doc-entrevista.jpg', 'paginas': 3,
  'origen': 'https://es.slideshare.net/slideshow/comunicacin-no-verbal-en-una-entrevista/35103311',
  'titulo_original': P[0] + ' ' + P[1],
  'bloques': [
    ['fuente', [P[2], a, b, P[4]]],
    ['p', P[5]], ['p', P[6]], ['p', P[7]], ['p', P[8]], ['p', P[9]], ['p', P[10] + ' ' + P[11]], ['p', P[12]], ['p', P[13]],
    ['p', P[14]], ['p', P[15]], ['p', P[16]], ['p', P[17]], ['p', P[18]], ['firma', P[19]],
  ]})

# ---------------------------------------------------------------- ¿Cuántas inteligencias hay?
P = fuente('cuntas-inteligencias-hay')
intel = []
for i in range(8, 16):
    t = P[i][2:]  # quita la viñeta "- "
    m = re.match(r'(Inteligencia (?:Lógico-Matemática|Corporal, Cinestésica|Interpersonal \(social\)|\w+))\s*(.*)$', t)
    intel.append([m.group(1).strip(), m.group(2)])
e1, e2 = corta(P[17], 'De acuerdo a la Programación')
u1, u2 = corta(P[26], 'Ejecutas')
DOCS.append({
  'slug': 'cuantas-inteligencias-hay', 'titulo': '¿Cuántas inteligencias hay?', 'subtitulo': '', 'tema': 'Aprendizaje', 'img': 'doc-tambor.jpg', 'paginas': 3,
  'origen': 'https://es.slideshare.net/slideshow/cuntas-inteligencias-hay/35589866',
  'bloques': [
    ['p', P[0]], ['p', P[1]], ['destacado', P[2]], ['p', P[3]], ['p', P[4]], ['p', P[5]], ['p', P[6]], ['p', P[7]],
    ['inteligencias', intel, P[16]],
    ['p', e1], ['p', e2],
    ['etapas', [[P[18][2:], P[19], P[20]], [P[21][2:], *corta(P[22], '(')], [P[23][2:], *corta(P[24], '(')], [P[25][2:], u1, u2]]],
    ['cita', P[27], P[28]], ['firma', P[29]],
  ]})

# ---------------------------------------------------------------- El botón azul
P = fuente('el-botn-azl')
DOCS.append({
  'slug': 'el-boton-azul', 'titulo': P[0], 'subtitulo': '', 'tema': 'Liderazgo', 'img': 'doc-boton.jpg', 'paginas': 1,
  'origen': 'https://es.slideshare.net/slideshow/el-botn-azl/249955889',
  'bloques': [['p', P[1]], ['p', P[2]], ['p', P[3]], ['destacado', P[4]], ['p', P[5]], ['p', P[6]], ['cierre', P[7]], ['firma', P[8]]],
})

# ---------------------------------------------------------------- El factor jarrito de Tlaquepaque
P = fuente('el-factor-jarrito-de-tlaquepaqu-e')
j1, j2 = corta(P[27], 'Carl Gustav Jung')
DOCS.append({
  'slug': 'el-factor-jarrito-de-tlaquepaque', 'titulo': 'El factor jarrito de Tlaquepaque', 'subtitulo': '', 'tema': 'Servicio', 'img': 'doc-jarrito.jpg', 'paginas': 4,
  'origen': 'https://es.slideshare.net/slideshow/el-factor-jarrito-de-tlaquepaqu-e/33303220',
  'bloques': [
    ['definicion', P[0]], ['p', P[1]], ['destacado', P[2]], ['p', P[3]], ['p', P[4]],
    ['tabla', ['Persona que interactúa', 'Persona ofendida', 'Grado de Jarrito de Tlaquepaque'],
     [['Dice buenos días muy bajito', '¿Qué le hice?', 'Bajo'], ['Y no hace contacto visual', 'Lo voy a ignorar', '']]],
    ['p', P[8]], ['p', P[9]], ['p', P[10]], ['p', P[11]], ['p', P[12]],
    ['reparto', [['Personajes:', 'El Ejecutivo'], ['', 'La Recepcionista'], ['Lugar donde pasa la acción:', 'Oficina de Trabajo']]],
    ['escena', [P[16], P[17], P[18]]],
    ['p', P[19]], ['pasos', [[P[20], ''], [P[21], ''], [P[22], ''], [P[23], '']]],
    ['dato', '39%', P[24]],
    ['p', P[25]], ['p', P[26]], ['p', j1], ['p', j2],
    ['lista', [P[28][1:], P[29][1:], P[30][1:], P[31][1:]]],
    ['p', P[32]], ['cierre', P[33]], ['firma', P[34]],
  ]})

# ---------------------------------------------------------------- Empoderamiento
P = fuente('empoderamiento-32818528')
c1, c2 = corta(P[3], 'Isidro Huerta')
f1, f2 = corta(P[8], 'Una persona facultada')
DOCS.append({
  'slug': 'empoderamiento', 'titulo': 'Empoderamiento', 'subtitulo': 'El camino más directo para alcanzar los objetivos de un Equipo de trabajo.', 'tema': 'Liderazgo', 'img': 'doc-cometa.jpg', 'paginas': 3,
  'origen': 'https://es.slideshare.net/slideshow/empoderamiento-32818528/32818528',
  'titulo_original': P[0] + ' ' + P[1] + ' ' + P[2],
  'bloques': [
    ['cita', c1, c2], ['p', P[4]], ['p', P[5]], ['p', P[6]], ['p', P[7]], ['destacado', f1], ['p', f2], ['cierre', P[9]],
  ]})

# ---------------------------------------------------------------- ¿Te vendes o te dejas comprar?
P = fuente('te-vendes-o-te-dejas-comprar')
y1, y2 = corta(P[9], 'Dentro de nosotros')
DOCS.append({
  'slug': 'te-vendes-o-te-dejas-comprar', 'titulo': P[0], 'subtitulo': '', 'tema': 'Ventas', 'img': 'doc-vendes.jpg', 'paginas': 2,
  'origen': 'https://es.slideshare.net/slideshow/te-vendes-o-te-dejas-comprar/191121295',
  'autor_linea': P[1],
  'bloques': [
    ['p', P[2]], ['p', P[3]], ['p', P[4]], ['pregunta', P[5]], ['subtitulo', P[6]], ['p', P[7]], ['p', P[8]],
    ['p', y1], ['p', y2], ['p', P[10]], ['p', P[11]], ['p', P[12]], ['destacado', P[13]],
    ['cita', P[14], P[15]], ['p', P[16]], ['p', P[17]],
  ]})


def texto_de(b):
    """Todo el texto de un bloque, en orden de lectura."""
    t, *r = b
    if t in ('p', 'destacado', 'pregunta', 'subtitulo', 'cierre', 'firma', 'definicion'): return [r[0]]
    if t == 'pasos': return [x for par in r[0] for x in par if x]
    if t in ('lista', 'fuente', 'escena'): return r[0]
    if t == 'cita': return [r[0], r[1]]
    if t == 'dato': return [r[1]]
    if t == 'diagrama': return r[1][:2] + [r[0]] + r[1][2:]  # orden del diagrama original
    if t == 'inteligencias': return [x for par in r[0] for x in par] + [r[1]]
    if t == 'etapas': return [x for e in r[0] for x in e]
    if t == 'tabla': return r[0] + [c for f in r[1] for c in f]
    if t == 'reparto': return [x for f in r[0] for x in f]
    raise ValueError(t)


def palabras(s):
    return re.findall(r'\w+|[^\w\s]', s)


def verificar(doc, original):
    """Cada palabra y signo del original aparece en el documento, en el mismo orden, y nada más."""
    pub = palabras(' '.join(x for b in doc['bloques'] for x in texto_de(b)))
    ori = palabras(original)
    # Encabezados del original que el diseño muestra en la portada del documento
    quitar = palabras(doc.get('titulo_original', '') + ' ' + (doc['titulo'] if 'titulo_original' not in doc and doc['slug'] in ('el-boton-azul', 'te-vendes-o-te-dejas-comprar') else '') + ' ' + doc.get('autor_linea', ''))
    i = 0
    for w in quitar:
        if i < len(ori) and ori[i] == w: i += 1
    return pub, ori[i:]


if __name__ == '__main__':
    T = json.load(open(os.path.join(BASE, 'fuentes', 'textos-documentos.json'), encoding='utf-8'))
    claves = {'actitud-positiva': 'actitud-positiva-32924185', 'comunicacion-no-verbal-en-una-entrevista': 'comunicacin-no-verbal-en-una-entrevista',
              'cuantas-inteligencias-hay': 'cuntas-inteligencias-hay', 'el-boton-azul': 'el-botn-azl', 'el-factor-jarrito-de-tlaquepaque': 'el-factor-jarrito-de-tlaquepaqu-e',
              'empoderamiento': 'empoderamiento-32818528', 'te-vendes-o-te-dejas-comprar': 'te-vendes-o-te-dejas-comprar'}
    os.makedirs(os.path.join(BASE, 'docs'), exist_ok=True)
    ok = True
    for d in DOCS:
        pub, ori = verificar(d, corrige(claves[d['slug']], ' '.join(' '.join(T[claves[d['slug']]]).split())))
        # se ignoran solo las viñetas de guion que el diseño convierte en viñeta gráfica
        pub2 = [w for w in pub if w not in '-–']; ori2 = [w for w in ori if w not in '-–']
        if pub2 != ori2:
            ok = False
            k = next((i for i, (a, b) in enumerate(zip(pub2, ori2)) if a != b), min(len(pub2), len(ori2)))
            print('DIFERENCIA', d['slug'], '| publicado:', ' '.join(pub2[k - 6:k + 8]), '| original:', ' '.join(ori2[k - 6:k + 8]))
        else:
            print('idéntico al original:', d['slug'], len(pub2), 'palabras y signos')
        json.dump(d, open(os.path.join(BASE, 'docs', d['slug'] + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(0 if ok else 1)
