#!/usr/bin/env python3
"""Reconstruit index.html à partir de src/template.html, des images et des polices."""
import base64, pathlib, re

racine = pathlib.Path(__file__).parent

def data(chemin, type_mime):
    return f"data:{type_mime};base64," + base64.b64encode((racine / chemin).read_bytes()).decode()

css = ""
for famille, poids, fichier in [("Sniglet", 400, "sniglet-latin-400-normal"),
                                ("Quicksand", 700, "quicksand-latin-700-normal"),
                                ("Simonetta", 400, "simonetta-latin-400-normal")]:
    css += f"@font-face{{font-family:{famille};font-weight:{poids};src:url({data(f'fonts/{fichier}.woff2', 'font/woff2')})}}\n"

def image(nom):
    if (racine / f"assets/{nom}.jpg").exists():
        return data(f"assets/{nom}.jpg", "image/jpeg")
    return data(f"assets/{nom}.png", "image/png")

html = (racine / "src/template.html").read_text(encoding="utf-8").replace("/*FONTS*/", css)
html = re.sub(r"\{\{(\w+)\}\}", lambda m: image(m[1]), html)
(racine / "index.html").write_text(html, encoding="utf-8")
