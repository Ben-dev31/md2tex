import re 
import pathlib as pl


class TemplateLoader:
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

