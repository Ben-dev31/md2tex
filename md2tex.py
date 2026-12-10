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

logging.basicConfig(level=logging.INFO)

LATEX_DOCUMENT_TEMPLATE = r"""\documentclass[11pt,a4paper]{article}

% Encodage et polices
\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[__LANG__]{babel}

% Mise en page
\usepackage{geometry}
\geometry{a4paper, margin=2.5cm}

% Mathématiques avancées
\usepackage{amsmath,amssymb,amsfonts}

% Graphiques et tableaux
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{array}

% Liens hypertextes
\usepackage{hyperref}
\hypersetup{
    colorlinks=true,
    linkcolor=blue,
    filecolor=magenta,      
    urlcolor=cyan,
    citecolor=blue
}

% Texte barré et souligné
\usepackage[normalem]{ulem}

% Blocs de code
\usepackage{listings}
\usepackage{xcolor}

\definecolor{codebg}{rgb}{0.96,0.96,0.96}
\definecolor{codecomment}{rgb}{0.25,0.5,0.35}
\definecolor{codekeyword}{rgb}{0.13,0.13,1}
\definecolor{codestring}{rgb}{0.8,0.1,0.1}

\lstdefinestyle{moderncode}{
    backgroundcolor=\color{codebg},
    commentstyle=\color{codecomment}\textit,
    keywordstyle=\color{codekeyword}\textbf,
    numberstyle=\tiny\color{gray},
    stringstyle=\color{codestring},
    basicstyle=\ttfamily\footnotesize,
    breakatwhitespace=false,
    breaklines=true,
    captionpos=b,
    keepspaces=true,
    numbers=left,
    numbersep=8pt,
    showspaces=false,
    showstringspaces=false,
    showtabs=false,
    tabsize=4,
    frame=single,
    rulecolor=\color{black!20},
    literate=
      {á}{{\'a}}1 {é}{{\'e}}1 {í}{{\'i}}1 {ó}{{\'o}}1 {ú}{{\'u}}1
      {Á}{{\'A}}1 {É}{{\'E}}1 {Í}{{\'I}}1 {Ó}{{\'O}}1 {Ú}{{\'U}}1
      {à}{{\`a}}1 {è}{{\`e}}1 {ì}{{\`i}}1 {ò}{{\`o}}1 {ù}{{\`u}}1
      {À}{{\`A}}1 {È}{{\'E}}1 {Ì}{{\`I}}1 {Ò}{{\`O}}1 {Ù}{{\`U}}1
      {ä}{{\"a}}1 {ë}{{\"e}}1 {ï}{{\"i}}1 {ö}{{\"o}}1 {ü}{{\"u}}1
      {Ä}{{\"A}}1 {Ë}{{\"E}}1 {Ï}{{\"I}}1 {Ö}{{\"O}}1 {Ü}{{\"U}}1
      {â}{{\^a}}1 {ê}{{\^e}}1 {î}{{\^i}}1 {ô}{{\^o}}1 {û}{{\^u}}1
      {Â}{{\^A}}1 {Ê}{{\^E}}1 {Î}{{\^I}}1 {Ô}{{\^O}}1 {Û}{{\^U}}1
      {œ}{{\oe}}1 {Œ}{{\OE}}1 {æ}{{\ae}}1 {Æ}{{\AE}}1 {ç}{{\c c}}1
      {Ç}{{\c C}}1 {«}{{\guillemotleft}}1 {»}{{\guillemotright}}1
}
\lstset{style=moderncode}

__METADATA__

\begin{document}

__MAKETITLE__

__BODY__

\end{document}
"""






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
