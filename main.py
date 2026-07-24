from pathlib import Path
from ruamel.yaml import YAML
from ruamel.yaml.scalarstring import DoubleQuotedScalarString, LiteralScalarString
import shutil

INPUT_FILE = Path("raccourcis.yml")
OUTPUT_FILE = Path("/Users/quentinhauuy/Library/Application Support/espanso/match/base_output.yml")
MANUAL_CONFIG_FILE = Path("manual_config.yml")
MANUAL_CONFIG_DEST = Path("/Users/quentinhauuy/Library/Application Support/espanso/match/manual_config_output.yml")
OPTIONS = {
    "left",
    "right",
    "word",
    "case",
    "nosuffix"
}

yaml = YAML()
yaml.indent(mapping=2, sequence=4, offset=2)

with INPUT_FILE.open("r", encoding="utf-8") as f:
    shortcuts = yaml.load(f)

output = {
    "matches": []
}

for trigger, value in shortcuts.items():
    left_word = False
    right_word = False
    word = False
    propagate_case = True
    suffix = "ù"

    if isinstance(value, str):
        replace = value

    elif isinstance(value, list):
        if not value:
            raise ValueError(f"{trigger}: liste vide")

        replace = value[0]

        if not isinstance(replace, str):
            raise ValueError(f"{trigger}: le premier élément doit être une chaîne")

        for option in value[1:]:

            if option not in OPTIONS:
                raise ValueError(
                    f"{trigger}: option inconnue '{option}' "
                    f"(options possibles : {', '.join(sorted(OPTIONS))})"
                )

            if option == "left":
                left_word = True

            elif option == "right":
                right_word = True

            elif option == "word":
                word = True

            elif option == "case":
                propagate_case = False

            elif option == "nosuffix":
                suffix = ""

    else:
        raise ValueError(f"{trigger}: la valeur doit être une chaîne ou une liste")

    match = {
        "trigger": DoubleQuotedScalarString(trigger + suffix),
        "replace": (
            LiteralScalarString(replace)
            if "\n" in replace
            else DoubleQuotedScalarString(replace)
        )
    }

    if left_word:
        match["left_word"] = True
    if right_word:
        match["right_word"] = True
    if word:
        match["word"] = True
    if propagate_case:
        match["propagate_case"] = True

    output["matches"].append(match)

with OUTPUT_FILE.open("w", encoding="utf-8") as f:
    yaml.dump(output, f)

shutil.copy(
    MANUAL_CONFIG_FILE,
    MANUAL_CONFIG_DEST
)

print(f"config espanso chargée ✅")
