#!/usr/bin/env python3
"""Refait les vignettes du survol (assets/apercu_*.jpg). Nécessite Playwright et Pillow."""
import io, pathlib
from PIL import Image
from playwright.sync_api import sync_playwright

racine = pathlib.Path(__file__).resolve().parent
# section, avancement du défilement dans la section (0 = début, 1 = fin)
VUES = {"accueil": 0, "moi": .3, "formation": .92, "competences": .9, "projets": 0, "contact": 0}

with sync_playwright() as p:
    navigateur = p.chromium.launch()
    page = navigateur.new_page(viewport={"width": 1366, "height": 768})
    page.goto((racine / "index.html").as_uri())
    page.add_style_tag(content="nav,#barre{visibility:hidden!important}")
    page.wait_for_timeout(2000)
    for nom, avance in VUES.items():
        page.evaluate("""([id,a])=>{const e=document.getElementById(id),top=e.getBoundingClientRect().top+scrollY;
            scrollTo({top:top+Math.max(0,e.offsetHeight-innerHeight)*a,behavior:'instant'})}""", [nom, avance])
        page.wait_for_timeout(2500)
        image = Image.open(io.BytesIO(page.screenshot())).convert("RGB").resize((683, 384), Image.LANCZOS)
        image.save(racine / f"assets/apercu_{nom}.jpg", quality=72)
    navigateur.close()
