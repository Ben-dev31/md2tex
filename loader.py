import re 
import pathlib as pl


class SpecLoader:
    def __init__(self, template_path):
        self.template_path = pl.Path(template_path)
        self.regex = re.compile(r"^\s*([A-Za-z0-9_-]+)\s*=\s*([A-Za-z0-9_-]*)\s*$")
        self.parameters = {}
        self.row_template = ''
        self.template_content = self.load_template()

    def load_template(self):
        if not self.template_path.exists():
            raise FileNotFoundError(f"Le fichier de modèle '{self.template_path}' n'existe pas.")
        with open(self.template_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            for line in lines:
                self.row_template += line
                if line.strip() and not line.strip().startswith('#'):
                    match = self.regex.match(line)
                    if match:
                        key, value = match.groups()
                        if value == '' or value.lower() == 'none':
                            value = None
                        try:
                            value = int(value)
                        except (ValueError, TypeError):
                            value = value
                        self.parameters[key] = value
                        setattr(self, key, value)

    def get_parameters(self):
        return self.parameters

    def generate_template(self, output_path):
        template = self.row_template
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(template)
        f.close()

class LoadTemplate:
    def __init__(self, file = "template.tex", **kwargs):
        self.template_file = file 
        self.template_dir = kwargs.get("dir", None) 
        self.template_assets = kwargs.get("assets", None)

    def find_path(self, file_name):
        assets_dir = None 
        if self.template_assets is None:
            assets_dir = pl.Path(self.template_file).parent.resolve()
        else:
            assets_dir = pl.Path(self.template_assets).resolve()

        name = pl.Path(file_name).name
        if assets_dir.joinpath(name).exists():
            return assets_dir.joinpath(name).resolve()
        return None

    def load(self) -> str:
        if self.template_dir is not None:
            self.template_file = pl.Path(self.template_dir).joinpath(self.template_file)

        if self.template_file is None or not pl.Path(self.template_file).exists():
            raise FileNotFoundError(f"File named {self.template_file} is not existe in de provided directory")
        texte = ''
        with open(self.template_file, 'r', encoding='latin-1') as f:
            lines = f.readlines()
            for line in lines:
                match = re.search(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]*)\}", line)
                if match:
                    image_name = match.group(1)
                    image_path = self.find_path(image_name)
                    if image_path is None:
                        raise FileNotFoundError(f"The template specifies a file {image_name} that does not exist in the following directory {self.template_assets}")
                    texte += line.replace(image_name, str(image_path))
                else:
                    texte += line
        return texte
   

                    
if __name__ == "__main__":
    LT = LoadTemplate(assets=r'C:\Users\btchitche\Desktop\Biblio\docs\images')
    LT.load()