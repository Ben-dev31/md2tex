#!/usr/bin/env python3
"""
md2tex - Convertisseur Markdown vers LaTeX
Usage en ligne de commande ou comme module Python.
"""

import sys
import os, pathlib
import shutil
import tempfile
import argparse
from parser import MarkdownToLatex, extract_title
import subprocess
import logging
import traceback
from loader import LoadTemplate

logging.basicConfig(level=logging.INFO)

LT = LoadTemplate(assets=r'C:\Users\btchitche\Desktop\Biblio\docs\images')

LATEX_DOCUMENT_TEMPLATE = LT.load()


def main():
    parser = argparse.ArgumentParser(
        description="Convertit un fichier Markdown (.md) en fichier LaTeX (.tex)."
    )
    parser.add_argument(
        "init",
        help="Chemin vers le fichier Markdown (.md) à convertir."
    )
    parser.add_argument(
        "-o", "--output",
        default='tex',
        help="type de sortie (.tex, .pdf). Par défaut: <nom_du_fichier>.tex"
    )
    parser.add_argument(
        "-s", "--standalone",
        action="store_true",
        default=False,
        help="Génère un document LaTeX complet et autonome avec préambule et paquetages requis."
    )
    parser.add_argument(
        "-t", "--title",
        default="",
        help="Titre du document (si absent et en mode autonome, déduit du premier '# Titre')."
    )
    parser.add_argument(
        "-a", "--author",
        default="",
        help="Nom de l'auteur du document."
    )
    parser.add_argument(
        "-d", "--date",
        default="",
        help="Date du document (ex: '24 novembre 2026' ou '\\today')."
    )
    parser.add_argument(
        "--lang",
        default="french",
        help="Langue pour le paquet babel (défaut: french)."
    )
    parser.add_argument(
        "--no-numbering",
        action="store_true",
        default=False,
        help="Désactive la numérotation des sections (\\section* au lieu de \\section)."
    )

    args = parser.parse_args()



if __name__ == "__main__":
    main()
