from pathlib import Path

from ruamel.yaml import YAML
from ruamel.yaml.scalarstring import DoubleQuotedScalarString, LiteralScalarString


INPUT_FILE = Path("1.3 - input.yml")
OUTPUT_FILE = Path("1.4 - output.yml")

yaml = YAML()
yaml.width = 10_000
yaml.indent(mapping=2, sequence=4, offset=2)


# Lecture du fichier simplifié
with INPUT_FILE.open("r", encoding="utf-8") as f:
    shortcuts = yaml.load(f)


# Construction de la configuration Espanso
matches = []

for trigger, replace in shortcuts.items():
    # Toujours mettre le trigger entre guillemets doubles
    trigger = DoubleQuotedScalarString(str(trigger))

    # Pour les valeurs simples, forcer les guillemets doubles.
    # Pour les valeurs multilignes | ou |-, conserver le style d'origine.
    if not isinstance(replace, LiteralScalarString):
        replace = DoubleQuotedScalarString(str(replace))

    match = {
        "trigger": trigger,
        "replace": replace,
    }

    # Les triggers finissant par "ù" n'ont pas ces options
    if not str(trigger).endswith("ù"):
        match["word"] = True
        match["propagate_case"] = True

    matches.append(match)


output = {
    "matches": matches
}


# Écriture du fichier Espanso
with OUTPUT_FILE.open("w", encoding="utf-8") as f:
    yaml.dump(output, f)


print(f"Fichier généré : {OUTPUT_FILE}")