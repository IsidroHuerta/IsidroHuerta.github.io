# Mini podcast

Los 6 audios de Isidro en iVoox (`episodios.json`), con sus carátulas originales en `img/podcast/`.
El audio se reproduce desde iVoox, así las escuchas cuentan en su perfil. Reproductor: `js/podcast.js`.

```bash
python3 -I herramientas/podcast/generar.py .
```

Para agregar un episodio: súmalo a `episodios.json` (id, título, descripción, duración, página) con su carátula en `img/podcast/<id>.jpg` y vuelve a generar.
