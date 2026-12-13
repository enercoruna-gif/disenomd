# tools · validador del catálogo (MIT)

Herramientas open source (licencia MIT, ver `LICENSE` en esta carpeta) para mantener la calidad del catálogo de diseño.md.

## validate_catalog.py
Valida `docs/catalogo.json` sin dependencias externas (solo Python 3.8+):

- campos obligatorios y slugs únicos y bien formados
- URLs `https://`
- los 9 colores del sistema de diseño en formato `#RRGGBB`
- contraste WCAG (`text`/`background` y `on-primary`/`primary`, mínimo 4.5:1) como aviso

```bash
python3 tools/validate_catalog.py            # catálogo por defecto
python3 tools/validate_catalog.py otro.json --strict   # los avisos también fallan
python3 -m unittest discover -s tests        # tests
```

Úsalo como puerta de calidad antes de aceptar un DESIGN.md nuevo. El CI lo ejecuta en cada PR.
