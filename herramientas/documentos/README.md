# Documentos · "Bitácora de altura"

Artículos de Isidro (originales en SlideShare, pestaña Documentos) con diseño editorial dentro de **Contenido**.
El texto **no se reescribe**: `armar.py` toma los párrafos tal cual del original y verifica que el texto publicado
sea idéntico, palabra por palabra y signo por signo (solo cambia la forma: párrafo, cita, lista, tabla…).

```bash
python3 -I herramientas/documentos/armar.py herramientas/documentos   # arma docs/*.json y verifica
python3 -I herramientas/documentos/generar.py .                        # páginas en documentos/ y sección en el catálogo
```

- `fuentes/`: texto original extraído de SlideShare.
- Portadas: ilustración de línea por documento (`ILUS` en `generar.py`), sin fotografías.
- Estilos: `css/cenit.css`, sección "CONTENIDO · DOCUMENTOS".
