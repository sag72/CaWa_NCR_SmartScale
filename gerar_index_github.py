# -*- coding: utf-8 -*-
"""
Gera a página para o GitHub Pages (web/github/) a partir da página publicada no claude.ai:
    ncr_picklist_agora.html -> github/index.html

A página já é um documento completo (<!DOCTYPE html>), por isso é copiada tal e qual.

Uso:
    python gerar_index_github.py
"""

import os
import shutil

BASE = os.path.dirname(os.path.abspath(__file__))
PAGINAS = [
    ("ncr_picklist_agora.html", "index.html"),
]

os.makedirs(os.path.join(BASE, "github"), exist_ok=True)
for origem, destino in PAGINAS:
    caminho = os.path.join(BASE, "github", destino)
    shutil.copyfile(os.path.join(BASE, origem), caminho)
    print("Gerado:", caminho)
