from typing import Any


def fill_default_from_schema(json_dict: dict[str, Any], schema: dict[str, Any]):
    """
    set default values in a JSON schema recursively

    (if a value was set, do not attempt to replace it. If it is an invalid value,
    we will still return the object with the invalid value and throw an error later.)
    """
    for key in schema["properties"]:
        if "properties" in schema["properties"][key].keys():
            if key not in json_dict:
                json_dict[key] = fill_default_from_schema(
                    dict(), schema["properties"][key]
                )
            else:
                json_dict[key] = fill_default_from_schema(
                    json_dict[key], schema["properties"][key]
                )
            if len(json_dict[key]) == 0:  # No default found inside
                del json_dict[key]
        elif key not in json_dict and "default" in schema["properties"][key].keys():
            json_dict[key] = schema["properties"][key]["default"]
    return json_dict
