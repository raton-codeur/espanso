from pathlib import Path
from ruamel.yaml import YAML
from ruamel.yaml.scalarstring import DoubleQuotedScalarString, LiteralScalarString
import shutil

INPUT_FILE = Path("base.yml")
OUTPUT_FILE = Path("/Users/quentinhauuy/Library/Application Support/espanso/match/base_output.yml")
OTHER_FILE = Path("manual_config.yml")
OTHER_FILE_DEST = Path("/Users/quentinhauuy/Library/Application Support/espanso/match/manual_config_output.yml")

yaml = YAML()
yaml.width = 10_000
yaml.indent(mapping=2, sequence=4, offset=2)

with INPUT_FILE.open("r", encoding="utf-8") as f:
    shortcuts = yaml.load(f)

output = {
    "matches": []
}

for trigger, replace in shortcuts.items():
    trigger = DoubleQuotedScalarString(f"{trigger}ù") # on ajoute les guillemets et le "ù" final pour les triggers

    if not isinstance(replace, LiteralScalarString): # si la valeur n'est pas multiligne
        replace = DoubleQuotedScalarString(str(replace)) # on ajoute les guillemets

    matche = {
        "trigger": trigger,
        "replace": replace,
        "propagate_case": True
    }
    output["matches"].append(matche)

with OUTPUT_FILE.open("w", encoding="utf-8") as f:
    yaml.dump(output, f)

shutil.copy(
    OTHER_FILE,
    OTHER_FILE_DEST
)

print(f"mis à jour avec succès ✅")
