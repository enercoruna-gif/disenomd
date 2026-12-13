# Contribuir a diseño.md

¡Gracias por querer mejorar el proyecto! / Thanks for helping.

## Qué puedes aportar
- **Nuevos DESIGN.md**: propón una web cuyo sistema de diseño merezca estar (abre un issue con la plantilla "Proponer DESIGN.md").
- **Correcciones**: colores, tipografías o espaciados que no coincidan con la web de origen.
- **Herramientas** en `tools/` (validador, auditor, scripts) y sus tests.
- **Traducciones y documentación.**

## Flujo
1. Haz un fork y crea una rama (`git checkout -b mi-cambio`).
2. Si tocas `tools/` o `docs/catalogo.json`, ejecuta:
   ```bash
   python3 -m unittest discover -s tests
   python3 tools/validate_catalog.py
   ```
3. Abre un PR describiendo qué cambia y por qué. El CI debe pasar.

## Criterios para un DESIGN.md
- Colores en `#RRGGBB`, los 9 roles del sistema (`primary`, `on-primary`, `secondary`, `accent`, `background`, `surface`, `text`, `muted`, `border`).
- Contraste texto/fondo de al menos 4.5:1.
- Basado en estilo visual observable; no copies código, textos ni logotipos protegidos.

## Licencias
- Los DESIGN.md y el catálogo: CC BY 4.0 (ver `LICENSE` de la raíz).
- El código de `tools/` y `tests/`: MIT (ver `tools/LICENSE`).
Al contribuir aceptas que tu aportación se publique bajo la licencia de la carpeta correspondiente.

Se aplica el [Código de conducta](CODE_OF_CONDUCT.md).
