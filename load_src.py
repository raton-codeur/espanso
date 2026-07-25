from ruamel.yaml.scalarstring import DoubleQuotedScalarString, LiteralScalarString
from define import OPTIONS

def load_src(a, b):
    for trigger, value in a.items():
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

        b["matches"].append(match)
