def check_src(b):
    matches = b["matches"]

    for i, current in enumerate(matches):
        current_trigger = str(current["trigger"])
        current_has_propagate_case = "propagate_case" in current

        for previous in matches[:i]:
            previous_trigger = str(previous["trigger"])
            previous_has_propagate_case = "propagate_case" in previous

            if current_trigger == previous_trigger:
                raise ValueError(
                    f"Collision : trigger défini plusieurs fois :\n"
                    f"  • '{current_trigger}'→'{current['replace']}'\n"
                    f"  • '{current_trigger}'→'{previous['replace']}'"
                )

            if current["replace"] == previous["replace"]:
                raise ValueError(
                    f"Collision : 2 triggers produisent le même texte :\n"
                    f"  • '{previous_trigger}'→'{previous['replace']}'\n"
                    f"  • '{current_trigger}'→'{current['replace']}'"
                )

            if (
                current_trigger.casefold() == previous_trigger.casefold()
                and current_has_propagate_case
                and previous_has_propagate_case
            ):
                raise ValueError(
                    f"Collision entre "
                    f"'{previous_trigger}'→'{previous['replace']}' et '{current_trigger}'→'{current['replace']}' : "
                    f"au moins l'un des deux doit avoir l'option 'case'"
                )
