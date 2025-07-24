from typing import List, Literal, TypedDict


class PreferHeader(TypedDict):
    return_: Literal["representation", "minimal"]
    include: List[str]
    omit: List[str]


def parse_prefer_header(header_value: str) -> PreferHeader:
    prefer: PreferHeader = {"return_": "representation", "include": [], "omit": []}

    if "return=minimal" in header_value:
        prefer["return_"] = "minimal"
    if "include=" in header_value:
        parts = header_value.split("include=")
        if len(parts) > 1:
            val = parts[1].split(";")[0].strip(' "')
            prefer["include"] = val.split()
    if "omit=" in header_value:
        parts = header_value.split("omit=")
        if len(parts) > 1:
            val = parts[1].split(";")[0].strip(' "')
            prefer["omit"] = val.split()

    return prefer
