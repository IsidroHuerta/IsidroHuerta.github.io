"""Agrega (o actualiza) una presentación rediseñada en el catálogo y, si se pide, en la portada.
Uso: python3 -I catalogo.py <raiz> <archivo-deck.py> [--portada]"""
import html, re, runpy, sys, os
R, ARCH = sys.argv[1], sys.argv[2]
D = runpy.run_path(ARCH)['DECK']; e = html.escape
portada = open(os.path.join(os.path.dirname(ARCH), 'portadas', D['slug'] + '.html'), encoding='utf-8').read()
n = len(D['laminas']); mins = max(2, round(n * .6))
texto = (D['titulo'] + ' ' + D['resumen'] + ' ' + D['categoria']).lower()

# Catálogo
p = R + '/presentaciones/index.html'; s = open(p, encoding='utf-8').read()
s = re.sub(r'\s*<a class="cat-card[^"]*" href="/presentaciones/' + D['slug'] + r'/".*?</a>', '', s, flags=re.S)
tarjeta = f'''
        <a class="cat-card" href="/presentaciones/{D['slug']}/" data-tipo="slides" data-tema="{e(D['categoria'])}" data-texto="{e(texto)}">
          <div class="deck-cover" aria-hidden="true" data-ui>{portada}</div>
          <div class="txt">
            <h2>{e(D['titulo'])}</h2>
            <p class="res">{e(D['resumen'])}</p>
            <p class="meta"><b class="deck-cat">{e(D['categoria'])}</b> · {n} láminas · {mins} min · {e(D['idioma'])}</p>
          </div>
        </a>'''
# Va justo después de la primera tarjeta (la destacada)
m = re.search(r'<a class="cat-card[^"]*".*?</a>', s, flags=re.S)
s = s[:m.end()] + tarjeta + s[m.end():]
# Un botón de filtro por cada tema que tenga al menos una tarjeta, en orden alfabético
temas = sorted(set(re.findall(r'<a class="cat-card[^"]*"[^>]*? data-tema="([^"]+)"', s)))
chips = ''.join(f'\n          <a class="chip" href="/presentaciones/?tema={t}" data-tema="{t}" aria-pressed="false">{t}</a>' for t in temas)
s = re.sub(r'(<a class="chip" href="/presentaciones/" data-tema="" aria-pressed="true">Todas</a>)(?:\s*<a class="chip" href="/presentaciones/\?tema=[^"]*"[^>]*>[^<]*</a>)*', lambda m: m.group(1) + chips, s, count=1)
open(p, 'w', encoding='utf-8').write(s)

if '--portada' in sys.argv:
    p = R + '/index.html'; s = open(p, encoding='utf-8').read()
    nuevo = f'''<a class="deck rv" href="/presentaciones/{D['slug']}/">
          <div class="deck-cover" aria-hidden="true" data-ui>{portada}</div>
          <div class="deck-in">
            <h3>{e(D['titulo'])}</h3>
            <p class="meta"><b class="deck-cat">{e(D['categoria'])}</b> · {n} láminas · {mins} min</p>
          </div>
        </a>'''
    if f'href="/presentaciones/{D["slug"]}/"' not in s:
        # Reemplaza la segunda tarjeta de la sección "Contenido"
        bloque = re.search(r'<div class="decks">(.*?)\n    </div>\n  </div>\n</section>', s, flags=re.S)
        tarjetas = re.findall(r'<a class="deck rv[^"]*".*?</a>', bloque.group(1), flags=re.S)
        s = s.replace(tarjetas[1], nuevo, 1)
    total = len(re.findall(r'<a class="cat-card', open(R + '/presentaciones/index.html', encoding='utf-8').read()))
    s = re.sub(r'Ver (las \d+ presentaciones|todo el contenido)', 'Ver todo el contenido', s)
    open(p, 'w', encoding='utf-8').write(s)
print('catálogo actualizado:', D['slug'])
