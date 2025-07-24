from rdflib.namespace import DefinedNamespace, Namespace
from rdflib.term import URIRef


class SOSA(DefinedNamespace):
    """
    Sensor, Observation, Sample, and Actuator (SOSA) ontology.
    See: https://www.w3.org/TR/vocab-ssn/
    """

    _NS = Namespace("http://www.w3.org/ns/sosa/")

    # Classes
    Observation: URIRef
    Sensor: URIRef
    Actuator: URIRef
    Sample: URIRef
    Sampling: URIRef
    Platform: URIRef
    Procedure: URIRef
    ObservableProperty: URIRef
    FeatureOfInterest: URIRef
    Result: URIRef

    # Object Properties
    hasFeatureOfInterest: URIRef
    hasResult: URIRef
    madeBySensor: URIRef
    madeByActuator: URIRef
    usedProcedure: URIRef
    observedProperty: URIRef
    hasSimpleResult: URIRef
    isSampleOf: URIRef
    hosts: URIRef
    isHostedBy: URIRef

    # Data Properties
    resultTime: URIRef
    phenomenonTime: URIRef

    # Annotation Properties
    comment: URIRef
    label: URIRef


__all__ = ["SOSA"]
