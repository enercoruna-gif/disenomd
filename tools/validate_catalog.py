#!/usr/bin/env python3
"""Valida docs/catalogo.json de diseño.md.

Comprueba campos obligatorios, slugs únicos, colores hex válidos y el contraste
WCAG entre texto/fondo y on-primary/primary. Sin dependencias externas.

Uso:  python3 tools/validate_catalog.py [ruta/catalogo.json] [--strict]
Salida: código 0 si no hay errores (con --strict, los avisos también fallan).
"""
import json
import re
import sys
from pathlib import Path

HEX = re.compile(r"^#[0-9A-Fa-f]{6}$")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED = ("slug", "nombre", "categoria", "url", "colores")
COLORES = ("primary", "on-primary", "secondary", "accent", "background",
           "surface", "text", "muted", "border")
PARES_CONTRASTE = (("text", "background", 4.5), ("on-primary", "primary", 4.5))


def luminance(hex_color):
    def canal(c):
        c /= 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * canal(r) + 0.7152 * canal(g) + 0.0722 * canal(b)


def contrast(a, b):
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def validate(items):
    errors, warnings, seen = [], [], set()
    if not isinstance(items, list):
        return ["La raíz del catálogo debe ser una lista"], []
    for i, it in enumerate(items):
        name = it.get("slug", f"#{i}") if isinstance(it, dict) else f"#{i}"
        if not isinstance(it, dict):
            errors.append(f"{name}: la entrada debe ser un objeto")
            continue
        for k in REQUIRED:
            if not it.get(k):
                errors.append(f"{name}: falta el campo '{k}'")
        slug = it.get("slug")
        if slug:
            if not SLUG.match(slug):
                errors.append(f"{name}: slug inválido (usa minúsculas, números y guiones)")
            if slug in seen:
                errors.append(f"{name}: slug duplicado")
            seen.add(slug)
        url = it.get("url", "")
        if url and not url.startswith("https://"):
            errors.append(f"{name}: la url debe empezar por https://")
        col = it.get("colores") or {}
        for k in COLORES:
            if k not in col:
                errors.append(f"{name}: falta el color '{k}'")
            elif not HEX.match(str(col[k])):
                errors.append(f"{name}: color '{k}' no es hex #RRGGBB ({col[k]!r})")
        for fg, bg, minimo in PARES_CONTRASTE:
            if HEX.match(str(col.get(fg, ""))) and HEX.match(str(col.get(bg, ""))):
                ratio = contrast(col[fg], col[bg])
                if ratio < minimo:
                    warnings.append(f"{name}: contraste {fg}/{bg} = {ratio:.2f} (< {minimo})")
    return errors, warnings


def main(argv):
    strict = "--strict" in argv
    args = [a for a in argv if not a.startswith("--")]
    path = Path(args[0]) if args else Path(__file__).resolve().parent.parent / "docs" / "catalogo.json"
    items = json.loads(path.read_text(encoding="utf-8"))
    errors, warnings = validate(items)
    for w in warnings:
        print("AVISO ", w)
    for e in errors:
        print("ERROR ", e)
    print(f"{len(items)} entradas · {len(errors)} errores · {len(warnings)} avisos")
    return 1 if errors or (strict and warnings) else 0


def cli():
    """Punto de entrada del comando `disenomd-validate`."""
    sys.exit(main(sys.argv[1:]))


if __name__ == "__main__":
    cli()
