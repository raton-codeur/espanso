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
                    f"Collision : '{current_trigger}' est défini plusieurs fois :\n"
                    f"'{current['replace']}' / '{previous['replace']}'"
                )

            if (
                current_trigger.casefold() == previous_trigger.casefold()
                and current_has_propagate_case
                and previous_has_propagate_case
            ):
                raise ValueError(
                    f"Collision entre "
                    f"'{previous_trigger}'→'{previous['replace']}' et '{current_trigger}'→'{current['replace']}'\n"
                    f"Au moins l'un des deux doit avoir l'option 'case'"
                )
