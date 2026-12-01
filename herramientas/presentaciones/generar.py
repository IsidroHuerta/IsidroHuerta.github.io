"""Genera la página de una presentación rediseñada para el sitio estático de Cenit.
Uso: python3 -I generar.py <raiz-del-sitio> <archivo-deck.py>
El archivo del deck define DECK = {...} (ver planes.py)."""
import html, os, re, runpy, sys

RAIZ, ARCH = sys.argv[1], sys.argv[2]
D = runpy.run_path(ARCH)['DECK']
e = html.escape


def pie(n, total, claro=False):
    logo = 'cenit-logo-navy.svg' if claro else 'cenit-logo-blanco.svg'
    return f'<div class="lam-pie"><img src="/img/{logo}" alt="" width="601" height="240" loading="lazy"><span>{n} / {total}</span></div>'


def ruta(n, total):
    """Ruta de vuelo: un punto por lección y el avión en la lección actual."""
    pts = []
    for i in range(1, total + 1):
        x = 20 + (i - 1) * (560 / (total - 1))
        clase = 'hecho' if i < n else ('actual' if i == n else '')
        pts.append(f'<circle class="{clase}" cx="{x:.1f}" cy="20" r="{5 if i == n else 3.2}"/>')
    x = 20 + (n - 1) * (560 / (total - 1))
    avion = f'<path class="avion" transform="translate({x:.1f} 20) rotate(90)" d="M0-12 2-4 11 1v3L2 1.5 1.5 8 4.5 10v2.2L0 11l-4.5 1.2V10L-1.5 8-2 1.5-11 4V1l9-5z"/>'
    return f'<svg class="ruta" viewBox="0 0 600 40" aria-hidden="true"><line x1="20" y1="20" x2="580" y2="20"/>{"".join(pts)}{avion}</svg>'


def lamina(l, n, total):
    t = l['tipo']
    if t == 'fotoportada':
        fondo = '<img class="lam-fondo" src="' + l['img'] + '" alt="" loading="lazy">'
        cuerpo = f'''    <img class="lam-logo" src="/img/cenit-logo-blanco.svg" alt="" width="601" height="240" loading="lazy">
    <div class="fp-tx"><h3 class="lam-t">{l['titulo']}</h3><p class="lam-x">{l['texto']}</p></div>
    <p class="lam-autor">Isidro Huerta · Cenit Comunicaciones</p>'''
        return f'<div class="lam lam-fotoportada {D["clase"]}" data-n="{n}">{locals().get('fondo', '')}<div class="lam-in">{cuerpo}</div></div>'
    if t == 'pase':
        cuerpo = f'''<div class="pase">
      <div class="pase-main">
        <p class="pase-et">Boarding pass · Lesson {l['leccion']:02d} / {l['de']:02d}</p>
        <h3 class="lam-t">{l['titulo']}</h3>
        <p class="lam-x">{l['texto']}</p>
      </div>
      <div class="pase-talon">
        <div><span>From</span><b>{l['desde']}</b></div>
        <div><span>To</span><b>{l['hacia']}</b></div>
        <div class="pase-fila"><div><span>Gate</span><b>{l['leccion']:02d}</b></div><div><span>Seat</span><b>{l.get('asiento', '1A')}</b></div></div>
      </div>
    </div>
    {ruta(l['leccion'], l['de'])}
    {pie(n, total)}'''
        return f'<div class="lam lam-pase {D["clase"]}" data-n="{n}">{locals().get('fondo', '')}<div class="lam-in">{cuerpo}</div></div>'
    if t == 'mitad':
        cuerpo = f'''<img class="mitad-img" src="{l['img']}" alt="" loading="lazy">
    <div class="mitad-tx">
      <p class="pase-et">{f"Lesson {l['leccion']:02d} / {l['de']:02d}" if 'leccion' in l else l.get('etiqueta', '')}</p>
      <h3 class="lam-t">{l['titulo']}</h3>
      <p class="lam-x">{l['texto']}</p>
      {ruta(l['leccion'], l['de']) if 'leccion' in l else ''}
    </div>
    {pie(n, total)}'''
        return f'<div class="lam lam-mitad {D["clase"]}" data-n="{n}">{locals().get('fondo', '')}<div class="lam-in">{cuerpo}</div></div>'
    if t == 'fotodato':
        fondo = '<img class="lam-fondo" src="' + l['img'] + '" alt="" loading="lazy">'
        cuerpo = f'''    <div class="fd-tx">
      <p class="pase-et">{l['etiqueta'] if l.get('etiqueta') else f"Lesson {l['leccion']:02d} / {l['de']:02d} · {l['titulo']}"}</p>
      <p class="lam-dato">{l['dato']}</p>
      <p class="lam-x">{l['texto']}</p>
    </div>
    {pie(n, total)}'''
        return f'<div class="lam lam-fotodato {D["clase"]}" data-n="{n}">{locals().get('fondo', '')}<div class="lam-in">{cuerpo}</div></div>'
    if t == 'sobre':
        cuerpo = f'''<p class="sobre-et">{l['etiqueta']}</p>
    <h3 class="lam-t">{l['titulo']}</h3>
    <p class="lam-x">{l['texto']}</p>
    {pie(n, total)}'''
        return f'<div class="lam lam-sobre {D["clase"]}" data-n="{n}">{locals().get('fondo', '')}<div class="lam-in">{cuerpo}</div></div>'
    if t == 'cierre':
        fondo = '<img class="lam-fondo" src="' + l['img'] + '" alt="" loading="lazy">'
        cuerpo = f'''    <div class="ci-tx"><h3 class="lam-t">{l['titulo']}</h3><p class="lam-x">{l['texto']}</p>
    <p class="lam-cta">Conversemos · isidrohuerta.github.io</p></div>
    {pie(n, total)}'''
        return f'<div class="lam lam-fotocierre {D["clase"]}" data-n="{n}">{locals().get('fondo', '')}<div class="lam-in">{cuerpo}</div></div>'
    if t == 'idea':
        et = f'<p class="sobre-et">{l["etiqueta"]}</p>' if l.get('etiqueta') else ''
        cuerpo = f'''{et}<h3 class="lam-t">{l['titulo']}</h3>{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}
    {pie(n, total)}'''
        return f'<div class="lam lam-idea2 {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'pregunta':
        cuerpo = f'''<div class="preg"><p class="sobre-et">{l.get('etiqueta', 'Pregunta')}</p>
      <h3 class="lam-t">{l['titulo']}</h3><p class="lam-x">{l.get('texto', '')}</p></div>
    {pie(n, total)}'''
        return f'<div class="lam lam-pregunta {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'dato':
        cuerpo = f'''{f'<p class="sobre-et">{l["etiqueta"]}</p>' if l.get('etiqueta') else ''}
    <p class="lam-dato{' largo' if len(l['dato']) > 14 else ''}">{l['dato']}</p>
    {f'<h3 class="lam-t">{l["titulo"]}</h3>' if l.get('titulo') else ''}{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}
    {pie(n, total)}'''
        return f'<div class="lam lam-dato2 {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'curva':
        # Gráfica: crecimiento lineal (casi plano) contra crecimiento compuesto (exponencial)
        pts = ' '.join(f'{40 + i * 5.2:.1f},{230 - 200 * (1.1 ** (i * 365 / 100) / 1.1 ** 365) ** .12:.1f}' for i in range(101))
        svg = f'''<svg class="curva" viewBox="0 0 600 260" aria-hidden="true">
      <g class="rejilla">{''.join(f'<line x1="40" x2="560" y1="{30 + k * 40}" y2="{30 + k * 40}"/>' for k in range(6))}</g>
      <line class="eje" x1="40" y1="230" x2="560" y2="230"/>
      <polyline class="lineal" points="40,230 560,224"/>
      <polyline class="comp" points="{pts}"/>
      <circle class="comp-p" cx="560" cy="30" r="6"/>
      <text x="548" y="215" text-anchor="end">{l['lineal']}</text>
      <text class="t-comp" x="548" y="24" text-anchor="end">{l['compuesto']}</text>
      <text class="t-dias" x="40" y="252">Día 1</text><text class="t-dias" x="560" y="252" text-anchor="end">Día 365</text>
    </svg>'''
        cuerpo = f'''<div class="curva-tx"><p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3><p class="lam-x">{l['texto']}</p></div>
    {svg}
    {pie(n, total)}'''
        return f'<div class="lam lam-curva {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'red':
        import math
        items = l['puntos']; k = len(items); nodos = []
        for i, it in enumerate(items):
            a = -math.pi / 2 + i * 2 * math.pi / k
            x, y = 50 + 36 * math.cos(a), 50 + 38 * math.sin(a)
            nodos.append(f'<span class="nodo" style="left:{x:.1f}%;top:{y:.1f}%">{it}</span>')
            nodos.append(f'<i class="radio" style="transform:rotate({math.degrees(a):.1f}deg)"></i>')
        cuerpo = f'''<div class="red-tx"><p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3>{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}</div>
    <div class="redv"><span class="centro">{l['centro']}</span>{''.join(nodos)}</div>
    {pie(n, total)}'''
        return f'<div class="lam lam-red {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'capas':
        aros = ''.join(f'<span class="aro" style="--i:{i};--k:{len(l["puntos"])}"><b>{it}</b></span>' for i, it in enumerate(l['puntos']))
        cuerpo = f'''<div class="red-tx"><p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3>{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}</div>
    <div class="capas">{aros}</div>
    {pie(n, total)}'''
        return f'<div class="lam lam-capas {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'triada':
        c = ''.join(f'<span class="circ c{i}"><b>{it}</b></span>' for i, it in enumerate(l['puntos']))
        cuerpo = f'''<div class="red-tx"><p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3>{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}</div>
    <div class="triada">{c}</div>
    {pie(n, total)}'''
        return f'<div class="lam lam-triada {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'roles':
        tarjetas = ''.join(f'<div class="rol{" contra" if r.get("contra") else ""}"><span class="flecha" aria-hidden="true">{"←" if r.get("contra") else "→"}</span><b>{r["nombre"]}</b><p>{r["texto"]}</p></div>' for r in l['roles'])
        cuerpo = f'''<p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3>
    <div class="roles">{tarjetas}</div>
    {pie(n, total)}'''
        return f'<div class="lam lam-roles {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'linea':
        # Línea de tiempo: marcas puntuales ('a') o tramos ('a' a 'b'), en % del ancho
        ms = []
        for m in l['marcas']:
            clase = 'marca' + (' tramo' if 'b' in m else '') + (' dest' if m.get('d') else '') + (' abajo' if m.get('abajo') else '')
            ancho = f';width:{m["b"] - m["a"]:.2f}%' if 'b' in m else ''
            ms.append(f'<div class="{clase}" style="left:{m["a"]:.2f}%{ancho}"><i></i><span><b>{m["t"]}</b>{m.get("s", "")}</span></div>')
        cuerpo = f'''<div class="linea-tx"><p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3>{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}</div>
    <div class="linea"><div class="linea-eje"></div>{''.join(ms)}<span class="linea-izq">{l['escala'][0]}</span><span class="linea-der">{l['escala'][1]}</span></div>
    {pie(n, total)}'''
        return f'<div class="lam lam-linea {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t in ('especie', 'especies'):
        # Diagrama de las especies sobre los últimos 5 millones de años (izquierda: hace 5 M; derecha: hoy)
        E = D['especies']; sel = l.get('i', -1)
        filas = []
        for i, sp in enumerate(E):
            izq = (5 - sp['desde']) / 5 * 100; w = max((sp['desde'] - sp['hasta']) / 5 * 100, .6)
            filas.append(f'<div class="sp{" sel" if i == sel or (t == "especies" and sp.get("d")) else ""}"><span class="sp-n">{sp["corto"]}</span><span class="sp-pista"><i style="left:{izq:.2f}%;width:{w:.2f}%"></i></span></div>')
        reglas = ''.join(f'<span style="left:{k * 20}%">{("hace 5 M" if k == 0 else str(5 - k) + " M") if k < 5 else "hoy"}</span>' for k in range(6))
        graf = f'<div class="gantt">{"".join(filas)}<div class="gantt-regla"><span class="sp-n"></span><span class="sp-pista">{reglas}</span></div></div>'
        if t == 'especie':
            sp = E[sel]
            tx = f'''<div class="esp-tx"><p class="sobre-et">{sp['grupo']}</p><h3 class="lam-t">{sp['nombre']}</h3>
      <p class="esp-et">Habitó la Tierra</p><p class="lam-dato">{sp['dur']}</p><p class="lam-x">{sp['rango']}</p></div>'''
            l.setdefault('titulo', sp['nombre']); l.setdefault('dato', sp['dur']); l.setdefault('texto', sp['rango'])
        else:
            tx = f'''<div class="esp-tx"><p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3>{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}</div>'''
        cuerpo = f'''{tx}
    {graf}
    {pie(n, total)}'''
        return f'<div class="lam lam-especie {"lam-especies " if t == "especies" else ""}{D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'cifras':
        # Varias cifras lado a lado; 'nivel' (0-1) dibuja una barra vertical de llenado
        items = []
        for c in l['cifras']:
            nivel = f'<span class="nivel"><i style="transform:scaleY({c["nivel"]:.3f})"></i></span>' if 'nivel' in c else ''
            items.append(f'<div class="cifra">{nivel}<div><p class="cifra-n{' largo' if any(len(x['n']) > 8 for x in l['cifras']) else ''}">{c["n"]}</p><b>{c["t"]}</b>{f"<p>{c['x']}</p>" if c.get('x') else ''}</div></div>')
        cuerpo = f'''<p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3>
    <div class="cifras" style="--k:{len(items)}">{''.join(items)}</div>
    {f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}
    {pie(n, total)}'''
        return f'<div class="lam lam-cifras {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'lista':
        items = ''.join(f'<li><span>{it}</span></li>' for it in l['puntos'])
        cuerpo = f'''<div class="red-tx"><p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3>{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}</div>
    <ul class="lista">{items}</ul>
    {pie(n, total)}'''
        return f'<div class="lam lam-lista {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'ciclo':
        import math
        k = len(l['pasos']); nodos = []
        for i, p in enumerate(l['pasos']):
            a = -math.pi / 4 + i * 2 * math.pi / k
            x, y = 50 + 50 * math.cos(a), 50 + 50 * math.sin(a)
            nodos.append(f'<span class="paso" style="left:{x:.1f}%;top:{y:.1f}%"><em>Paso {i + 1}</em>{p}</span>')
        cuerpo = f'''<div class="red-tx"><p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3>{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}</div>
    <div class="ciclo"><svg viewBox="0 0 200 200" aria-hidden="true"><defs><marker id="pt{n}" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 10 5 0 10z" fill="#c9a961"/></marker></defs>
      {''.join(f'<path class="arco" marker-end="url(#pt{n})" d="M{100 + 80 * math.cos(-math.pi / 4 + i * 2 * math.pi / k + .32):.2f} {100 + 80 * math.sin(-math.pi / 4 + i * 2 * math.pi / k + .32):.2f} A80 80 0 0 1 {100 + 80 * math.cos(-math.pi / 4 + (i + 1) * 2 * math.pi / k - .32):.2f} {100 + 80 * math.sin(-math.pi / 4 + (i + 1) * 2 * math.pi / k - .32):.2f}"/>' for i in range(k))}
      <text x="100" y="96" text-anchor="middle">{l.get('centro', '')}</text><text class="sub" x="100" y="112" text-anchor="middle">{l.get('centro2', '')}</text></svg>{''.join(nodos)}</div>
    {pie(n, total)}'''
        return f'<div class="lam lam-ciclo {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'escalera':
        k = len(l['pasos'])
        pasos = ''.join(f'<div class="esc" style="height:{34 + i * 52 / (k - 1):.0f}%"><span>{i + 1:02d}</span><b>{p}</b></div>' for i, p in enumerate(l['pasos']))
        cuerpo = f'''<div class="red-tx"><p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3>{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}</div>
    <div class="escalera">{pasos}</div>
    {pie(n, total)}'''
        return f'<div class="lam lam-escalera {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'onda':
        import math
        def senal(ciclos, amp, w=600, h=80):
            pts = ' '.join(f'{x:.1f},{h / 2 - amp * math.sin(x / w * ciclos * 2 * math.pi):.1f}' for x in range(0, w + 1, 2))
            return f'<svg class="senal" viewBox="0 0 {w} {h}" preserveAspectRatio="none" aria-hidden="true"><polyline points="{pts}"/></svg>'
        if l.get('todas'):
            filas = ''.join(f'<div class="onda-fila{" sel" if o.get("d") else ""}"><div class="onda-n"><b>{o["nombre"]}</b><span>{o["hz"]}</span></div>{senal(o["ciclos"], o.get("amp", 26))}<p>{o["estado"]}</p></div>' for o in l['ondas'])
            cuerpo = f'''<p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3>
    <div class="ondas">{filas}</div>
    {pie(n, total)}'''
            return f'<div class="lam lam-ondas {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
        items = ''.join(f'<li>{it}</li>' for it in l['puntos'])
        cuerpo = f'''<div class="onda-cab"><div><p class="sobre-et">{l.get('etiqueta', 'Ondas cerebrales')}</p><h3 class="lam-t">{l['titulo']}</h3></div><p class="onda-hz">{l['hz']}<span>ciclos por segundo (Hz)</span></p></div>
    {senal(l['ciclos'], l.get('amp', 28), h=90)}
    <ul class="lista">{items}</ul>
    {pie(n, total)}'''
        l.setdefault('texto', ' · '.join(l['puntos']))
        return f'<div class="lam lam-onda {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'respira':
        # Ciclo de respiración: sube al inhalar, se sostiene, baja al exhalar, pausa abajo
        import math
        fases = [('Inhala', l['tiempos'][0]), ('Mantén', l['tiempos'][1]), ('Exhala', l['tiempos'][2]), ('Pausa', l['tiempos'][3])]
        tot = sum(f[1] for f in fases); W, alto, bajo = 600, 24, 136
        x = 0; pts = []; etis = []
        for i, (nom, tt) in enumerate(fases):
            w = tt / tot * W
            for s in range(0, 21):
                u = s / 20; px = x + u * w
                if i == 0: py = bajo - (bajo - alto) * (1 - math.cos(u * math.pi)) / 2
                elif i == 1: py = alto
                elif i == 2: py = alto + (bajo - alto) * (1 - math.cos(u * math.pi)) / 2
                else: py = bajo
                pts.append(f'{px:.1f},{py:.1f}')
            etis.append(f'<div class="fase" style="width:{tt / tot * 100:.2f}%"><b>{tt}</b><span>{nom}</span></div>')
            x += w
        svg = f'<svg class="respiro" viewBox="0 0 {W} 160" preserveAspectRatio="none" aria-hidden="true"><polyline points="{" ".join(pts)}"/></svg>'
        cuerpo = f'''<div class="onda-cab"><div><p class="sobre-et">{l.get('etiqueta', 'Ejercicio de respiración · Chi Kung')}</p><h3 class="lam-t">{l['titulo']}</h3></div><p class="onda-hz">{l['hz']}<span>ondas {l['onda']}</span></p></div>
    <div class="respira">{svg}<div class="fases">{''.join(etis)}</div></div>
    <p class="lam-x">Tiempos por fase. Repite el ciclo con calma; cuenta mentalmente.</p>
    {pie(n, total)}'''
        l.setdefault('texto', ', '.join(f'{nom}: {tt} tiempos' for nom, tt in fases))
        return f'<div class="lam lam-respira {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'escena':
        # Escena de guion: encabezado de lugar y hora, narración y, si hay, un diálogo
        dial = f'<blockquote class="dialogo"><cite>{l["quien"]}</cite>{l["dialogo"]}</blockquote>' if l.get('dialogo') else ''
        cuerpo = f"""<p class="escena-enc"><span>{l.get('cap', '')}</span>{l['lugar']}</p>
    {f'<h3 class="lam-t">{l["titulo"]}</h3>' if l.get('titulo') else ''}{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}{dial}
    {pie(n, total, True)}"""
        if l.get('dialogo'): l.setdefault('texto', l['dialogo'])
        return f'<div class="lam lam-escena {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'ficha':
        campos = ''.join(f'<div class="campo"><span>{k}</span><b>{v}</b></div>' for k, v in l['campos'])
        sil = '<div class="silueta" aria-hidden="true"><svg viewBox="0 0 100 120"><circle cx="50" cy="38" r="22"/><path d="M8 120c0-30 18-48 42-48s42 18 42 48z"/></svg><span>?</span></div>' if l.get('silueta') else ''
        sello = f'<span class="sello">{l["sello"]}</span>' if l.get('sello') else ''
        cuerpo = f"""<div class="ficha{' con-sil' if sil else ''}">
      {sil}<div class="ficha-main"><p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3><div class="campos">{campos}</div></div>{sello}
    </div>
    {pie(n, total)}"""
        l.setdefault('texto', ' · '.join(f'{k}: {v}' for k, v in l['campos']))
        return f'<div class="lam lam-ficha {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'versus':
        a_, b_ = l['lados']
        cuerpo = f"""<div class="vs-lado"><p class="sobre-et">{a_['etiqueta']}</p><h3 class="lam-t">{a_['titulo']}</h3><p class="lam-x">{a_['texto']}</p></div>
    <span class="vs-centro">vs</span>
    <div class="vs-lado claro"><p class="sobre-et">{b_['etiqueta']}</p><h3 class="lam-t">{b_['titulo']}</h3><p class="lam-x">{b_['texto']}</p></div>
    {pie(n, total)}"""
        l.setdefault('titulo', a_['titulo'] + ' vs ' + b_['titulo']); l.setdefault('texto', a_['texto'] + ' ' + b_['texto'])
        return f'<div class="lam lam-versus {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'paso':
        # Reloj de pasos: un segmento por paso; los hechos en dorado, el actual resaltado
        import math
        k, p = l['de'], l['paso']; segs = []
        for i in range(k):
            a0 = -math.pi / 2 + i * 2 * math.pi / k + .06; a1 = -math.pi / 2 + (i + 1) * 2 * math.pi / k - .06
            x0, y0, x1, y1 = 100 + 84 * math.cos(a0), 100 + 84 * math.sin(a0), 100 + 84 * math.cos(a1), 100 + 84 * math.sin(a1)
            clase = 'hecho' if i < p - 1 else ('actual' if i == p - 1 else '')
            segs.append(f'<path class="{clase}" d="M{x0:.2f} {y0:.2f} A84 84 0 0 1 {x1:.2f} {y1:.2f}"/>')
        reloj = f'<svg class="reloj" viewBox="0 0 200 200" aria-hidden="true">{"".join(segs)}<text x="100" y="112" text-anchor="middle">{p:02d}</text><text class="de" x="100" y="136" text-anchor="middle">de {k:02d}</text></svg>'
        cuerpo = f"""<div class="paso-tx"><p class="sobre-et">Paso {p} de {k}</p><h3 class="lam-t">{l['titulo']}</h3>{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}</div>
    {reloj}
    {pie(n, total, True)}"""
        return f'<div class="lam lam-paso {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'tareas':
        grupos = ''.join(f'<div class="grupo"><b>{g}</b><ul>{"".join(f"<li><i></i>{x}</li>" for x in xs)}</ul></div>' for g, xs in l['grupos'])
        cuerpo = f"""<div class="tareas-cab"><div><p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3></div><p class="tareas-cols"><span>Prioridad A · B · C</span><span>Responsable</span><span>Fecha límite</span></p></div>
    <div class="tareas">{grupos}</div>
    {pie(n, total, True)}"""
        l.setdefault('texto', ' · '.join(f'{g}: ' + ', '.join(xs) for g, xs in l['grupos']))
        return f'<div class="lam lam-tareas {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    if t == 'agenda':
        filas = ''.join(f'<div class="bloque{" dest" if b.get("d") else ""}"><span>{b["h"]}</span><b>{b["t"]}</b></div>' for b in l['bloques'])
        cuerpo = f"""<div class="red-tx"><p class="sobre-et">{l.get('etiqueta', '')}</p><h3 class="lam-t">{l['titulo']}</h3>{f'<p class="lam-x">{l["texto"]}</p>' if l.get('texto') else ''}</div>
    <div class="agenda">{filas}</div>
    {pie(n, total)}"""
        return f'<div class="lam lam-agenda {D["clase"]}" data-n="{n}"><div class="lam-in">{cuerpo}</div></div>'
    raise ValueError(t)


def sin_tags(s):
    return re.sub(r'<[^>]+>', '', s)


L = D['laminas']; total = len(L)
laminas = [lamina(l, i + 1, total) for i, l in enumerate(L)]
minis = ''.join(f'<button type="button" data-i="{i}" aria-label="Ir a la lámina {i + 1}" aria-current="{"true" if i == 0 else "false"}"><span aria-hidden="true" style="display:block">{h}</span></button>\n' for i, h in enumerate(laminas))
trans = ''.join(
    f'<li><b>{sin_tags(l.get("titulo", ""))}</b>' + (f'<p>{l["dato"]}</p>' if l.get('dato') else '') + (f'<p>{sin_tags(l["texto"])}</p>' if l.get('texto') else '')
    + (f'<p>{sin_tags(" · ".join(l.get("puntos") or l.get("pasos")))}</p>' if (l.get('puntos') or l.get('pasos')) and l['tipo'] not in ('onda', 'red', 'capas', 'triada') else '')
    + (f'<p>{sin_tags(" · ".join(c["n"] + " " + c["t"] for c in l["cifras"]))}</p>' if l.get('cifras') else '')
    + (f'<p>{sin_tags(" · ".join(b["h"] + " " + b["t"] for b in l["bloques"]))}</p>' if l.get('bloques') else '') + '</li>\n'
    for l in L)
url = f'https://isidrohuerta.github.io/presentaciones/{D["slug"]}/'

plantilla = open(os.path.join(RAIZ, 'presentaciones/planes-airports-and-life/index.html'), encoding='utf-8').read()
cabeza = plantilla[:plantilla.index('<section class="visor-sec"')]
cola = plantilla[plantilla.index('</main>'):]
cabeza = re.sub(r'<title>.*?</title>', f'<title>{e(D["titulo"])} · Cenit Comunicaciones</title>', cabeza, flags=re.S)
cabeza = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + e(D['resumen']), cabeza)
cabeza = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + e(D['titulo']), cabeza)
cabeza = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + e(D['resumen']), cabeza)
cabeza = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, cabeza)

cuerpo = f'''<section class="visor-sec" aria-labelledby="t-pres">
  <div class="wrap">
    <div class="visor-top">
      <h1 id="t-pres">{e(D['titulo'])}</h1>
      <p class="miga"><a href="/presentaciones/">Contenido</a> · {e(D['categoria'])} · {total} láminas</p>
    </div>
    <div class="visor" data-ui id="visor" tabindex="0" aria-roledescription="presentación" aria-label="{e(D['titulo'])}. Usa las flechas para cambiar de lámina.">
      <div class="pista" id="pista" aria-live="polite">
{chr(10).join(laminas)}
      </div>
      <div class="visor-nav"><button type="button" id="ant" aria-label="Lámina anterior">‹</button><button type="button" id="sig" aria-label="Lámina siguiente">›</button></div>
    </div>
    <div class="barra">
      <button type="button" id="ant2" aria-label="Lámina anterior">‹</button>
      <span class="cuenta" id="cuenta">1 / {total}</span>
      <button type="button" id="sig2" aria-label="Lámina siguiente">›</button>
      <span class="avance" aria-hidden="true"><i id="avance" style="transform:scaleX({1 / total:.4f})"></i></span>
      <button type="button" id="completa" aria-label="Pantalla completa">⤢ <span>Pantalla completa</span></button>
    </div>
    <div class="miniaturas" data-ui id="minis" aria-label="Láminas">
{minis}    </div>
  </div>
</section>

<section class="visor-info" aria-label="Sobre esta presentación">
  <div class="wrap">
    <div class="principal">
      <p class="lead resumen">{e(D['resumen'])}</p>
      <div class="autor">
        <span class="av"><img src="/img/equipo/isidro-huerta.jpg" alt="" loading="lazy"></span>
        <span><b>Isidro Huerta</b><span>{total} láminas · {max(2, round(total * .6))} min · {e(D['idioma'])}</span></span>
      </div>
      <div class="acciones">
        <button class="btn primary sm" type="button" id="compartir" data-url="{url}" data-titulo="{e(D['titulo'])}">Compartir</button>
      </div>
      <div class="transcripcion">
        <h2>Contenido de la presentación</h2>
        <ol>
{trans}        </ol>
      </div>
    </div>
    <aside class="lateral" aria-label="Más contenido">
      <div class="cta-lateral">
        <h2>¿Quieres llevarlo a tu caso?</h2>
        <p>En una mini mentoría trabajamos este tema con tu situación real. Sin compromiso.</p>
        <a class="btn gold" href="/#contacto">Conversemos</a>
      </div>
    </aside>
  </div>
</section>

'''
destino = os.path.join(RAIZ, 'presentaciones', D['slug'], 'index.html')
os.makedirs(os.path.dirname(destino), exist_ok=True)
open(destino, 'w', encoding='utf-8').write(cabeza + cuerpo + cola)
# Portada para usar en el catálogo
os.makedirs(os.path.join(os.path.dirname(os.path.abspath(ARCH)), 'portadas'), exist_ok=True); open(os.path.join(os.path.dirname(ARCH), 'portadas', D['slug'] + '.html'), 'w', encoding='utf-8').write(laminas[0])
print('ok', destino, total, 'láminas')
