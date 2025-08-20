from rdflib import URIRef
from rdflib.namespace import DefinedNamespace, Namespace


class FREQ(DefinedNamespace):
    # see also storage-service/src/config/stores.ttl
    Store: URIRef
    storeType: URIRef

    _NS = Namespace("http://www.intersect.cms.ornl.gov/ns/intersect#")
