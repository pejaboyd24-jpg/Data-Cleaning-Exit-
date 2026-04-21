import re

def clean_exit_year(raw: str) -> int:
    if raw is None:
        return None

    raw = raw.strip()

    # remove non-numeric characters (AD ASTR, S, etc.)
    raw = re.sub(r'[^0-9]', '', raw)

    if raw == "":
        return None

    # convert 2-digit year to 4-digit (assume 1900s)
    if len(raw) == 2:
        raw = "19" + raw

    return int(raw)
