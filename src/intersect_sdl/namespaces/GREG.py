from rdflib import Namespace, URIRef
from rdflib.namespace import DefinedNamespace


class Greg(DefinedNamespace):
    """
    OWL-Time Gregorian Calendar
    Generated from: https://www.w3.org/ns/time/gregorian#
    """

    January: URIRef
    February: URIRef
    March: URIRef
    April: URIRef
    May: URIRef
    June: URIRef
    July: URIRef
    August: URIRef
    September: URIRef
    October: URIRef
    November: URIRef
    December: URIRef

    _NS = Namespace("http://www.w3.org/ns/time/gregorian#")
