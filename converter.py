
import sys
import os, pathlib
import shutil
import tempfile
from md2tex import LATEX_DOCUMENT_TEMPLATE   # will be replaced by the get_template function
from parser import MarkdownToLatex, extract_title
import subprocess
import logging
logging.basicConfig(level=logging.INFO)


def detect_title_and_strip(content: str) -> tuple:
    """
    Détecte si le document commence par un titre de niveau 1 (# Mon Titre).
    Retourne (titre_trouve, contenu_sans_le_premier_titre).
    """
    lines = content.splitlines()
    for idx, line in enumerate(lines):
        if line.strip().startswith('# '):
            title = extract_title(line)
            # Retirer cette ligne de titre pour éviter qu'elle soit dupliquée après \maketitle
            remaining_lines = lines[:idx] + lines[idx + 1:]
            return title, "\n".join(remaining_lines)
    return "", content


def convert_markdown_to_latex(
    markdown_content: str,
    standalone: bool = False,
    title: str = "",
    author: str = "",
    date: str = "",
    language: str = "french",
    numbered_sections: bool = True
) -> str:
    r"""
    Convertit une chaîne de caractères Markdown en code LaTeX.

    :param markdown_content: Contenu source au format Markdown.
    :param standalone: Si True, génère un document LaTeX complet (.tex prêt à compiler).
    :param title: Titre du document (optionnel, extrait automatiquement si absent).
    :param author: Auteur du document.
    :param date: Date du document (par défaut aujourd'hui si standalone et titre présent).
    :param language: Langue pour le paquet babel (défaut 'french').
    :param numbered_sections: Si True, numérote les sections (\section vs \section*).
    :return: Code LaTeX généré.
    """
    body_content = markdown_content
    auto_title = ""

    if standalone:
        if not title:
            auto_title, body_content = detect_title_and_strip(markdown_content)
            title = auto_title
        else:
            # Si un titre explicite est donné, on enlève aussi le premier titre # s'il existe
            _, body_content = detect_title_and_strip(markdown_content)

    converter = MarkdownToLatex(
        numbered_sections=numbered_sections,
        default_language=language
    )
    latex_body = converter.parse(body_content)

    if not standalone:
        return latex_body

    # Construction des métadonnées du document autonome
    metadata_lines = []
    maketitle_str = ""

    if title:
        metadata_lines.append(f"\\title{{{converter.escape_latex(title)}}}")
        maketitle_str = "\\maketitle\n\\vspace{1em}\n"
    if author:
        metadata_lines.append(f"\\author{{{converter.escape_latex(author)}}}")
    elif title:
        metadata_lines.append(r"\author{}")
    if date:
        metadata_lines.append(f"\\date{{{converter.escape_latex(date)}}}")
    elif title:
        metadata_lines.append(r"\date{\today}")

    metadata_str = "\n".join(metadata_lines)

    result = LATEX_DOCUMENT_TEMPLATE
    result = result.replace("__LANG__", language)
    result = result.replace("__METADATA__", metadata_str)
    result = result.replace("__MAKETITLE__", maketitle_str)
    result = result.replace("__BODY__", latex_body.strip())

    return result


def convert_file(
    input_path: str,
    output_path: str = None,
    standalone: bool = False,
    title: str = "",
    author: str = "",
    date: str = "",
    language: str = "french",
    numbered: bool = True
) -> str:
    """
    Lit un fichier Markdown, le convertit et enregistre le résultat dans un fichier .tex.
    """
    with open(input_path, 'r', encoding='utf-8') as f:
        content = f.read()

    latex_code = convert_markdown_to_latex(
        content,
        standalone=standalone,
        title=title,
        author=author,
        date=date,
        language=language,
        numbered_sections=numbered
    )

    if output_path:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(latex_code)

    return latex_code


class Converter :
    def __init__(self, **kwargs):
        self.kwargs = kwargs 
        self.template = None 
        self.mdfile_name = kwargs.get("input_file")
        self.file_ext = pathlib.Path(self.mdfile_name).name.split('.')[-1]
        self.base = kwargs.get("workspace", None) or '.'
        self.output_file_name = kwargs.get('output_file', pathlib.Path(self.mdfile_name).name.removesuffix(self.file_ext)) 
    
    def convert_to_tex(self, temp_dir = None):
        if temp_dir is None:
            temp_dir = self.base
        logging.info(f"Conversion en LaTeX...")
        temp_tex_file = os.path.join(temp_dir, pathlib.Path(self.mdfile_name).name.replace(self.file_ext,'.tex'))
        convert_file(
            input_path=self.mdfile_name,
            output_path=temp_tex_file,
            standalone=True,
            title=self.kwargs.get('title', None),
            author=self.kwargs.get('author', None),
            date=self.kwargs.get('date', None),
            language=self.kwargs.get('lang', None),
            numbered=not self.kwargs.get('no_numbering', None)
        )

        return temp_tex_file

    def conver_to_pdf(self, temp_dir, temp_tex_file):
        logging.info(f"Compilation en PDF...")
        pdflatex = shutil.which("pdflatex")
        subprocess.run(
            [
                pdflatex,
                "-interaction=nonstopmode",
                "-output-directory",
                temp_dir,
                temp_tex_file
            ],
            check=True
        ) 
    
    def run(self, mode='tex'):
        if mode == 'tex':
            self.convert_to_tex()

        if mode == 'pdf':
            pdflatex = shutil.which("pdflatex")
            if pdflatex is None:
                logging.error(
                    "Impossible de générer le PDF : 'pdflatex' est introuvable. "
                    "Installez MiKTeX ou TeX Live et ajoutez pdflatex au PATH."
                )
                sys.exit(1)

            with tempfile.TemporaryDirectory(prefix="md2tex_") as temp_dir:
                temp_tex_file = self.convert_to_tex(temp_dir)
                self.conver_to_pdf(temp_dir, temp_tex_file)
                generated_pdf = os.path.join(temp_dir, pathlib.Path(temp_tex_file).name.replace('.tex', '.pdf'))
                shutil.move(generated_pdf, os.path.join(self.base, self.output_file_name + ".pdf"))
                shutil.move(temp_tex_file, os.path.join(self.base, self.output_file_name + ".tex"))

        logging.info(f"Conversion terminée. Fichiers générés : {self.output_file_name}.tex et {self.output_file_name}.pdf")

 