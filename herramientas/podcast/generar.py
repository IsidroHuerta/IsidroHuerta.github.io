"""Mini podcast de Isidro (audios en iVoox) con carátulas originales en cuadrícula tipo álbum.
- presentaciones/index.html: sección "Podcast" en Contenido (pestaña y filtros).
- index.html: fila de álbumes debajo de las slides destacadas de Contenido.
El audio se reproduce desde iVoox (listen_mn_<id>_1.mp3), así las escuchas cuentan en su perfil.
Uso: python3 -I generar.py <raiz-del-sitio>"""
import html, json, os, re, sys

RAIZ = sys.argv[1]
e = html.escape
E = json.load(open(os.path.join(RAIZ, 'herramientas', 'podcast', 'episodios.json'), encoding='utf-8'))


def partes(ep):
    """Separa la línea "Autor: …" de la descripción (texto original de iVoox)."""
    lineas = [x.strip() for x in ep['descripcion'].replace('\r', '').split('\n') if x.strip()]
    autor = re.sub(r'\s+', ' ', lineas[0][len('Autor:'):]).strip() if lineas and lineas[0].startswith('Autor:') else ''
    texto = ' '.join(lineas[1:] if autor else lineas)
    return autor, texto


def dur(ep):
    m = re.match(r'PT(?:(\d+)M)?(?:(\d+)S)?', ep['duracion'])
    return f'{int(m.group(1) or 0)}:{int(m.group(2) or 0):02d}'


def album(ep, catalogo=False):
    autor, texto = partes(ep)
    meta = (f'{e(autor)} · ' if autor else '') + dur(ep)
    extra = f' data-tipo="podcast" data-tema="{e(ep["tema"])}" data-texto="{e((ep["titulo"] + " " + autor + " " + texto + " " + ep["tema"] + " podcast audio").lower())}"' if catalogo else ''
    return f'''        <a class="album{' cat-card' if catalogo else ''}" href="{ep['pagina']}" data-audio="https://www.ivoox.com/listen_mn_{ep['id']}_1.mp3" data-titulo="{e(ep['titulo'])}" data-autor="{e(autor)}" data-img="/img/podcast/{ep['id']}.jpg"{extra}>
          <span class="album-art"><img src="/img/podcast/{ep['id']}.jpg" alt="" width="800" height="800" loading="lazy"><span class="album-play" aria-hidden="true"><svg class="i-play" viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg><svg class="i-pausa" viewBox="0 0 24 24"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></span></span>
          <span class="album-t">{e(ep['titulo'])}</span>
          <span class="album-m">{meta}</span>
          {f'<span class="album-d">{e(texto)}</span>' if catalogo else ''}
          <span class="sr">Escuchar</span>
        </a>
'''


REPRO = '''<!-- REPRODUCTOR -->
<div class="repro" id="repro" hidden>
  <div class="wrap">
    <img class="r-art" id="rArt" src="" alt="" width="56" height="56">
    <div class="r-info"><b id="rTit"></b><span id="rAut"></span></div>
    <div class="r-ctrl">
      <button type="button" class="r-salto" id="rAtras" aria-label="Retroceder 15 segundos"><svg viewBox="0 0 24 24"><path d="M12 5V2L7 6l5 4V7a6 6 0 1 1-6 6H4a8 8 0 1 0 8-8z"/></svg><span>15</span></button>
      <button type="button" class="r-play" id="rPlay" aria-label="Reproducir" style="--p:0"><svg class="i-play" viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg><svg class="i-pausa" viewBox="0 0 24 24"><path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/></svg></button>
      <button type="button" class="r-salto" id="rAdelante" aria-label="Adelantar 15 segundos"><svg viewBox="0 0 24 24"><path d="M12 5V2l5 4-5 4V7a6 6 0 1 0 6 6h2a8 8 0 1 1-8-8z"/></svg><span>15</span></button>
    </div>
    <div class="r-barra"><span id="rAct">0:00</span><input type="range" id="rPos" min="0" max="1000" value="0" step="1" aria-label="Posición del audio"><span id="rTot">0:00</span></div>
    <button type="button" class="r-vel" id="rVel" aria-label="Velocidad de reproducción">1×</button>
    <a class="r-ivoox" id="rIvoox" href="#" target="_blank" rel="noopener">iVoox</a>
    <button type="button" class="r-cerrar" id="rCerrar" aria-label="Cerrar reproductor">×</button>
  </div>
  <audio id="rAudio" preload="none"></audio>
</div>
<!-- /REPRODUCTOR -->
'''


def poner_script(s, v):
    s = re.sub(r'\n<script src="/js/podcast\.js[^"]*"></script>', '', s)
    return s.replace('</body>', f'<script src="/js/podcast.js?v={v}"></script>\n</body>', 1)


import hashlib
v = hashlib.sha256(open(os.path.join(RAIZ, 'js', 'podcast.js'), 'rb').read()).hexdigest()[:16]

# ---- Catálogo de Contenido
p = os.path.join(RAIZ, 'presentaciones', 'index.html'); s = open(p, encoding='utf-8').read()
sec = f'''<!-- PODCAST -->
<section class="cat cat-pod" id="podcast" aria-labelledby="t-pod">
  <div class="wrap">
    <div class="cat-sec-cab"><h2 id="t-pod">Podcast</h2><p>Historias breves para escuchar en un par de minutos.</p></div>
    <div class="albums">
{''.join(album(ep, True) for ep in E)}    </div>
  </div>
</section>
<!-- /PODCAST -->
'''
s = re.sub(r'<!-- PODCAST -->.*?<!-- /PODCAST -->\n', '', s, flags=re.S)
s = s.replace('<!-- /DOCUMENTOS -->\n', '<!-- /DOCUMENTOS -->\n' + sec, 1) if '<!-- /DOCUMENTOS -->' in s else s.replace('\n</main>', '\n' + sec + '</main>', 1)
if 'data-tipo="podcast" aria-pressed' not in s:
    s = s.replace('''<a class="tipo" href="/presentaciones/?tipo=documentos" data-tipo="documentos" aria-pressed="false">Documentos</a>''',
                  '''<a class="tipo" href="/presentaciones/?tipo=documentos" data-tipo="documentos" aria-pressed="false">Documentos</a>
        <a class="tipo" href="/presentaciones/?tipo=podcast" data-tipo="podcast" aria-pressed="false">Podcast</a>''')
s = s.replace("document.querySelectorAll('.cat-slides, .cat-docs')", "document.querySelectorAll('.cat-slides, .cat-docs, .cat-pod')")
s = re.sub(r'<!-- REPRODUCTOR -->.*?<!-- /REPRODUCTOR -->\n', '', s, flags=re.S)
s = s.replace('\n</main>', '\n</main>\n' + REPRO, 1)
temas = sorted(set(re.findall(r'<a class="(?:album )?cat-card[^"]*"[^>]*? data-tema="([^"]+)"', s)))
chips = ''.join(f'\n          <a class="chip" href="/presentaciones/?tema={t}" data-tema="{t}" aria-pressed="false">{t}</a>' for t in temas)
s = re.sub(r'(<a class="chip" href="/presentaciones/" data-tema="" aria-pressed="true">Todas</a>)(?:\s*<a class="chip" href="/presentaciones/\?tema=[^"]*"[^>]*>[^<]*</a>)*', lambda m: m.group(1) + chips, s, count=1)
open(p, 'w', encoding='utf-8').write(poner_script(s, v))

# ---- Portada: debajo de las slides destacadas
p = os.path.join(RAIZ, 'index.html'); s = open(p, encoding='utf-8').read()
bloque = f'''<!-- PODCAST -->
    <div class="pod-inicio">
      <div class="pod-cab"><h3>Mini podcast</h3><a href="/presentaciones/?tipo=podcast">Ver en Contenido</a></div>
      <div class="albums albums-fila">
{''.join(album(ep) for ep in E)}      </div>
    </div>
<!-- /PODCAST -->
'''
s = re.sub(r'<!-- PODCAST -->.*?<!-- /PODCAST -->\n', '', s, flags=re.S)
i = s.index('id="contenido-libre"'); j = s.index('\n  </div>\n</section>', i)
s = s[:j] + '\n' + bloque.rstrip('\n') + s[j:]
s = re.sub(r'<!-- REPRODUCTOR -->.*?<!-- /REPRODUCTOR -->\n', '', s, flags=re.S)
s = s.replace('\n</main>', '\n</main>\n' + REPRO, 1)
open(p, 'w', encoding='utf-8').write(poner_script(s, v))
print('ok', len(E), 'episodios')
