# Copyright 2024 ORNL
#
from rdflib.namespace import DefinedNamespace, Namespace
from rdflib.term import URIRef

from .SOSA import SOSA


class SSN(DefinedNamespace):
    """
    Semantic Sensor Network (SSN) ontology from W3C.
    See: https://www.w3.org/TR/vocab-ssn/
    """

    _NS = Namespace("http://www.w3.org/ns/ssn/")

    # Classes
    Deployment: URIRef
    System: URIRef
    Sensor: URIRef
    Stimulus: URIRef
    FeatureOfInterest: URIRef
    Property: URIRef
    Observation: URIRef
    Input: URIRef
    Output: URIRef
    Procedure: URIRef
    Platform: URIRef
    MeasurementCapability: URIRef
    MeasurementProperty: URIRef

    # Object Properties
    hasDeployment: URIRef
    deployedSystem: URIRef
    deployedOnPlatform: URIRef
    hasSubSystem: URIRef
    observes: URIRef
    implements: URIRef
    hasInput: URIRef
    hasOutput: URIRef
    isPropertyOf: URIRef
    inDeployment: URIRef

    # Data Properties
    hasValue: URIRef
    hasAccuracy: URIRef
    hasFrequency: URIRef
    hasLatency: URIRef
    hasResolution: URIRef
    hasSampleSize: URIRef
    hasRange: URIRef

    # Annotation Properties
    comment: URIRef
    label: URIRef


__all__ = ["SSN"]
