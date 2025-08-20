import re
from datetime import datetime
from typing import Any

from dateutil import parser
from pydantic import ValidationError

from intersect_sdl.rdf import year_month_pattern, year_pattern


def date_validator(value: str | Any) -> str | datetime | Any:
    """
    Checks if a string input matches xsd:gYear or xsd:gYearMonth, or can be parsed to a datetime
    :param value: str, input value
    :return: a string if input matches xsd:gYear or xsd:gYearMonth or a :class:`datetime.datetime` object,
    non-string inputs are returned unchanged
    :raises: pydantic.ValidationError in case a string can not be parsed to datetime.datetime
    """
    if isinstance(value, str) and not (
        re.match(year_pattern, value) or re.match(year_month_pattern, value)
    ):
        try:
            value = parser.parse(value)
        except TypeError as e:
            raise ValidationError from e
    return value
