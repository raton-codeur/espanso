from pathlib import Path

from ruamel.yaml import YAML
from ruamel.yaml.scalarstring import DoubleQuotedScalarString, LiteralScalarString


INPUT_FILE = Path("2.3 - input.yml")
OUTPUT_FILE = Path("/Users/quentinhauuy/Library/Application Support/espanso/match/base.yml")

yaml = YAML()
yaml.width = 10_000
yaml.indent(mapping=2, sequence=4, offset=2)


# Lecture du fichier simplifié
with INPUT_FILE.open("r", encoding="utf-8") as f:
    shortcuts = yaml.load(f)


# Construction de la configuration Espanso
matches = []

for trigger, replace in shortcuts.items():
    # "ù" est sous-entendu dans l'input :
    # on l'ajoute systématiquement au trigger
    trigger = DoubleQuotedScalarString(f"{trigger}ù")

    # Les valeurs multilignes conservent leur \n final s'il existe
    if isinstance(replace, LiteralScalarString) or "\n" in str(replace):
        replace = LiteralScalarString(str(replace))
    else:
        replace = DoubleQuotedScalarString(str(replace))

    match = {
        "trigger": trigger,
        "replace": replace,
        "propagate_case": True,
    }

    matches.append(match)


output = {
    "matches": matches
}


# Écriture du fichier Espanso
with OUTPUT_FILE.open("w", encoding="utf-8") as f:
    yaml.dump(output, f)


print(f"Fichier généré : {OUTPUT_FILE}")