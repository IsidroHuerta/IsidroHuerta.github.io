"""Genera la sección Documentos del apartado Contenido.
- documentos/<slug>/index.html: cada documento con diseño editorial (texto original, sin cambios).
- presentaciones/index.html: sección "Documentos" con las tarjetas, debajo de los slides.
Uso: python3 -I generar.py <raiz-del-sitio>   (antes: python3 -I armar.py herramientas/documentos)"""
import html, json, os, re, sys

RAIZ = sys.argv[1]
BASE = os.path.join(RAIZ, 'herramientas', 'documentos')
e = html.escape

# Orden de la colección (por fecha de publicación), tono de la portada y año
SERIE = [
    ('empoderamiento', 'navy', 2014), ('actitud-positiva', 'crema', 2014), ('el-factor-jarrito-de-tlaquepaque', 'oro', 2014),
    ('comunicacion-no-verbal-en-una-entrevista', 'navy', 2014), ('cuantas-inteligencias-hay', 'crema', 2014),
    ('te-vendes-o-te-dejas-comprar', 'navy', 2019), ('el-boton-azul', 'crema', 2021),
]

# Ilustraciones de línea (una por documento, tomadas de su propio texto)
ILUS = {
    'actitud-positiva': '<path d="M20 124h160"/><path d="M52 124a48 48 0 0 1 96 0"/><path d="M100 64V52M64 80l-8-8M136 80l8-8M44 106H32M156 106h12"/><circle class="a" cx="100" cy="86" r="6"/><path d="M100 93v20M100 113l-7 11M100 113l7 11M100 98l-12-12M100 98l12-12"/>',
    'comunicacion-no-verbal-en-una-entrevista': '<rect x="46" y="62" width="104" height="42" rx="3"/><rect x="84" y="28" width="32" height="24" rx="7"/><rect class="a-l" x="160" y="69" width="24" height="30" rx="7"/><path class="pt" d="M100 52v32h60"/><path class="a-l" d="M100 76h8v8"/><path d="M58 118h80"/>',
    'cuantas-inteligencias-hay': '<ellipse cx="100" cy="72" rx="50" ry="13"/><path d="M50 72v40a50 13 0 0 0 100 0V72"/><path class="a-l" d="M54 80l12 34 12-34 12 34 12-34 12 34 12-34 12 34 8-24"/><path d="M68 28l60 36M132 28l-60 36"/><circle class="a" cx="66" cy="27" r="4"/><circle class="a" cx="134" cy="27" r="4"/>',
    'el-boton-azul': '<ellipse cx="100" cy="116" rx="62" ry="16"/><path d="M38 116v8a62 16 0 0 0 124 0v-8"/><path class="azul-o" d="M60 88v16a40 12 0 0 0 80 0V88z"/><ellipse class="azul" cx="100" cy="88" rx="40" ry="12"/><ellipse class="brillo" cx="88" cy="85" rx="14" ry="3.5"/>',
    'el-factor-jarrito-de-tlaquepaque': '<ellipse cx="96" cy="44" rx="38" ry="8"/><path d="M58 44c-6 30-2 66 22 80h32c24-14 28-50 22-80"/><path d="M134 58c26-2 30 38-2 44"/><path d="M74 82a6 6 0 1 0 12 0a6 6 0 1 0-12 0M106 82a6 6 0 1 0 12 0a6 6 0 1 0-12 0M62 66h68" /><path class="a-l" d="M84 44l7 14-6 8 9 14-4 10"/>',
    'empoderamiento': '<path d="M140 18l26 30-26 44-26-44z"/><path d="M140 18v74M114 48h52"/><path class="a-l" d="M140 92c-6 10 8 14 0 24s8 14 0 24"/><path class="a-l" d="M134 104l12 4M134 124l12 4"/><path d="M140 92Q92 112 30 142"/><circle class="a" cx="30" cy="142" r="4"/>',
    'te-vendes-o-te-dejas-comprar': '<path d="M40 52h86l34 32-34 32H40z"/><circle class="a-l" cx="140" cy="84" r="6"/><path class="a-l" d="M146 84c16 0 18-26 34-30"/><text x="80" y="98" text-anchor="middle">Yo</text>',
}


def palabras(d):
    return sum(len(re.findall(r'\w+', json.dumps(b, ensure_ascii=False))) for b in d['bloques'])


def portada(d, num, tono, anio):
    return f'''<div class="cuaderno t-{tono}{' c-azul' if d['slug'] == 'el-boton-azul' else ''}">
  <div class="cu-top"><span>Bitácora de altura</span><span>N.º {num:02d}</span></div>
  <svg class="cu-ilus" viewBox="0 0 200 160" aria-hidden="true">{ILUS[d['slug']]}</svg>
  <div class="cu-tx"><h3 class="cu-t">{e(d['titulo'])}</h3>{f'<p class="cu-sub">{e(d["subtitulo"])}</p>' if d['subtitulo'] else ''}</div>
  <div class="cu-pie"><span>Isidro Huerta</span><span>{d['tema']} · {anio}</span></div>
</div>'''


def bloque(b, primero):
    t, *r = b
    if t == 'p': return f'<p{" class=\"capital\"" if primero else ""}>{e(r[0])}</p>'
    if t == 'destacado': return f'<p class="d-destacado">{e(r[0])}</p>'
    if t == 'pregunta': return f'<p class="d-pregunta">{e(r[0])}</p>'
    if t == 'subtitulo': return f'<h2 class="d-sub">{e(r[0])}</h2>'
    if t == 'cierre': return f'<p class="d-cierre">{e(r[0])}</p>'
    if t == 'firma': return f'<p class="d-firma">{e(r[0])}</p>'
    if t == 'definicion': return f'<p class="d-def{" capital" if primero else ""}">{e(r[0])}</p>'
    if t == 'pasos':
        lis = ''
        for tx, nota in r[0]:
            m = re.match(r'^(\d+\.-)\s*(.*)$', tx)
            num, cuerpo = (m.group(1), m.group(2)) if m else ('', tx)
            lis += f'<li><span class="n">{num}</span><div><b>{e(cuerpo)}</b>{f"<em>{e(nota)}</em>" if nota else ""}</div></li>'
        return f'<ol class="d-pasos">{lis}</ol>'
    if t == 'lista': return '<ul class="d-lista">' + ''.join(f'<li>{e(x)}</li>' for x in r[0]) + '</ul>'
    if t == 'fuente': return '<div class="d-fuente">' + ''.join(f'<p>{e(x)}</p>' for x in r[0]) + '</div>'
    if t == 'escena': return '<div class="d-escena">' + ''.join(f'<p>{e(x)}</p>' for x in r[0]) + '</div>'
    if t == 'cita': return f'<blockquote class="d-cita"><p>{e(r[0])}</p><cite>{e(r[1])}</cite></blockquote>'
    if t == 'dato': return f'<div class="d-dato"><span>{e(r[0])}</span><p>{e(r[1])}</p></div>'
    if t == 'diagrama':
        items = ''.join(f'<li>{e(x)}</li>' for x in r[1])
        return f'<figure class="d-diagrama"><span class="centro">{e(r[0])}</span><ul>{items}</ul></figure>'
    if t == 'inteligencias':
        cards = ''.join(f'<li><b>{e(n)}</b><span>{e(x.lstrip("-– "))}</span></li>' for n, x in r[0])  # el guion separador se dibuja como corte de línea
        return f'<figure class="d-intel"><ul>{cards}</ul><figcaption>{e(r[1])}</figcaption></figure>'
    if t == 'etapas':
        cards = ''.join(f'<li><span class="n">{i + 1:02d}</span><b>{e(a)}</b><p>{e(x)}</p><em>{e(c)}</em></li>' for i, (a, x, c) in enumerate(r[0]))
        return f'<ol class="d-etapas">{cards}</ol>'
    if t == 'tabla':
        cab = ''.join(f'<th scope="col">{e(x)}</th>' for x in r[0])
        filas = ''.join('<tr>' + ''.join(f'<td>{e(c)}</td>' for c in f) + '</tr>' for f in r[1])
        return f'<div class="d-tabla"><table><thead><tr>{cab}</tr></thead><tbody>{filas}</tbody></table></div>'
    if t == 'reparto':
        return '<dl class="d-reparto">' + ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in r[0]) + '</dl>'
    raise ValueError(t)


def extracto(d, n=150):
    for b in d['bloques']:
        if b[0] in ('p', 'definicion'):
            t = b[1]
            return t if len(t) <= n else t[:t.rfind(' ', 0, n)].rstrip(',;:') + '…'
    return ''


DOCS = []
for i, (slug, tono, anio) in enumerate(SERIE):
    d = json.load(open(os.path.join(BASE, 'docs', slug + '.json'), encoding='utf-8'))
    d.update(num=i + 1, tono=tono, anio=anio, min=max(1, round(palabras(d) / 200)))
    d['cover'] = portada(d, i + 1, tono, anio)
    DOCS.append(d)

plantilla = open(os.path.join(RAIZ, 'presentaciones/planes-airports-and-life/index.html'), encoding='utf-8').read()
cabeza0 = plantilla[:plantilla.index('<section class="visor-sec"')]
cola = plantilla[plantilla.index('</main>'):]


def tarjeta(d, clase='cat-card doc-card'):
    return f'''        <a class="{clase}" href="/documentos/{d['slug']}/" data-tipo="documentos" data-tema="{e(d['tema'])}" data-texto="{e((d['titulo'] + ' ' + d['subtitulo'] + ' ' + d['tema'] + ' ' + ' '.join(json.dumps(b, ensure_ascii=False) for b in d['bloques'])).lower()[:600])}">
          <div class="doc-cover" aria-hidden="true">{d['cover']}</div>
          <div class="txt">
            <h2>{e(d['titulo'])}</h2>
            <p class="res">{e(extracto(d))}</p>
            <p class="meta"><b class="deck-cat">{e(d['tema'])}</b> · {d['paginas']} {'página' if d['paginas'] == 1 else 'páginas'} · {d['min']} min de lectura</p>
          </div>
        </a>
'''


for d in DOCS:
    url = f'https://isidrohuerta.github.io/documentos/{d["slug"]}/'
    resumen = extracto(d, 155)
    cab = re.sub(r'<title>.*?</title>', f'<title>{e(d["titulo"])} · Cenit Comunicaciones</title>', cabeza0, flags=re.S)
    for prop in ('name="description"', 'property="og:description"'):
        cab = re.sub(r'(<meta ' + prop + r' content=")[^"]*', lambda m: m.group(1) + e(resumen), cab)
    cab = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + e(d['titulo']), cab)
    cab = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, cab)
    cuerpo = ''.join(bloque(b, k == 0) for k, b in enumerate(d['bloques']))
    otros = [x for x in DOCS if x['slug'] != d['slug']]
    k = DOCS.index(d); mas = (otros[k:] + otros[:k])[:3]
    pag = f'''<section class="doc-hero" aria-labelledby="t-doc">
  <div class="wrap">
    <div class="doc-hero-tx">
      <p class="miga"><a href="/presentaciones/">Contenido</a> · <a href="/presentaciones/?tipo=documentos">Documentos</a> · {e(d['tema'])}</p>
      <h1 id="t-doc">{e(d['titulo'])}</h1>
      {f'<p class="doc-sub">{e(d["subtitulo"])}</p>' if d['subtitulo'] else ''}
      <div class="autor">
        <span class="av"><img src="/img/equipo/isidro-huerta.jpg" alt="" loading="lazy"></span>
        <span><b>Isidro Huerta</b><span>{d['paginas']} {'página' if d['paginas'] == 1 else 'páginas'} · {d['min']} min de lectura · {d['anio']}</span></span>
      </div>
    </div>
    <div class="doc-hero-cover" aria-hidden="true">{d['cover']}</div>
  </div>
</section>

<section class="doc" aria-label="Documento">
  <div class="wrap">
    <article class="doc-cuerpo">
{cuerpo}
    </article>
    <aside class="lateral doc-lat" aria-label="Más contenido">
      <div class="doc-ficha">
        <span>Bitácora de altura · N.º {d['num']:02d}</span>
        <button class="btn primary sm" type="button" id="compartir" data-url="{url}" data-titulo="{e(d['titulo'])}">Compartir</button>
      </div>
      <div class="cta-lateral">
        <h2>¿Quieres llevarlo a tu caso?</h2>
        <p>En una mini mentoría trabajamos este tema con tu situación real. Sin compromiso.</p>
        <a class="btn gold" href="/#contacto">Conversemos</a>
      </div>
    </aside>
  </div>
</section>

<section class="doc-mas" aria-labelledby="t-mas">
  <div class="wrap">
    <h2 id="t-mas">Más documentos</h2>
    <div class="doc-grid">
{''.join(tarjeta(x, 'doc-card') for x in mas)}    </div>
  </div>
</section>

<script>
  (function () {{
    var b = document.getElementById('compartir'); if (!b) return;
    b.addEventListener('click', function () {{
      var d = {{ title: b.dataset.titulo, url: new URL(b.dataset.url, location.href).href }};
      if (navigator.share) {{ navigator.share(d).catch(function () {{ }}); return; }}
      navigator.clipboard.writeText(d.url).then(function () {{ b.textContent = 'Enlace copiado'; setTimeout(function () {{ b.textContent = 'Compartir'; }}, 1800); }});
    }});
  }})();
</script>
'''
    destino = os.path.join(RAIZ, 'documentos', d['slug'], 'index.html')
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    open(destino, 'w', encoding='utf-8').write(cab + pag + cola)

# Sección "Documentos" en el catálogo de Contenido
p = os.path.join(RAIZ, 'presentaciones', 'index.html'); s = open(p, encoding='utf-8').read()
sec = f'''<!-- DOCUMENTOS -->
<section class="cat cat-docs" id="documentos" aria-labelledby="t-docs">
  <div class="wrap">
    <div class="cat-sec-cab"><h2 id="t-docs">Documentos</h2><p>Artículos e historias escritos por Isidro. Para leer con calma.</p></div>
    <div class="doc-grid" id="docGrid">
{''.join(tarjeta(d) for d in DOCS)}    </div>
  </div>
</section>
<!-- /DOCUMENTOS -->
'''
s = re.sub(r'<!-- DOCUMENTOS -->.*?<!-- /DOCUMENTOS -->\n', '', s, flags=re.S)
s = s.replace('<!-- PODCAST -->', sec + '<!-- PODCAST -->', 1) if '<!-- PODCAST -->' in s else s.replace('\n\n</main>', '\n' + sec + '\n</main>', 1)
temas = sorted(set(re.findall(r'<a class="cat-card[^"]*"[^>]*? data-tema="([^"]+)"', s)))
chips = ''.join(f'\n          <a class="chip" href="/presentaciones/?tema={t}" data-tema="{t}" aria-pressed="false">{t}</a>' for t in temas)
s = re.sub(r'(<a class="chip" href="/presentaciones/" data-tema="" aria-pressed="true">Todas</a>)(?:\s*<a class="chip" href="/presentaciones/\?tema=[^"]*"[^>]*>[^<]*</a>)*', lambda m: m.group(1) + chips, s, count=1)
open(p, 'w', encoding='utf-8').write(s)
print('ok', len(DOCS), 'documentos')
