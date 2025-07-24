from typing import Union

from intersect_sdl.rdf import LiteralField


def forceLiteralField(value: Union[str, LiteralField]) -> LiteralField:
    """
    Convert a string to a LiteralField
    :param value: input value
    :param datatype: Optional URIRef
    :return: LiteralField
    """
    if isinstance(value, str):
        value = LiteralField(value=value)
    return value