from enum import Enum

from rdflib import TIME

from intersect_sdl.namespaces import Greg

GREG_URL = "http://www.opengis.net/def/uom/ISO-8601/0/Gregorian"


class DayOfWeek(Enum):
    Monday = TIME.Monday
    Tuesday = TIME.Tuesday
    Wednesday = TIME.Wednesday
    Thursday = TIME.Thursday
    Friday = TIME.Friday
    Saturday = TIME.Saturday
    Sunday = TIME.Sunday


class MonthOfYear(Enum):
    January = Greg.January
    February = Greg.February
    March = Greg.March
    April = Greg.April
    May = Greg.May
    June = Greg.June
    July = Greg.July
    August = Greg.August
    September = Greg.September
    October = Greg.October
    November = Greg.November
    December = Greg.December
