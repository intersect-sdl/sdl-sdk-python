from typing import Union

from pydantic import AnyHttpUrl, ConfigDict, Field

from intersect_sdl.rdf import LiteralField, RDFModel
from intersect_sdl.namespaces import GEOSPARQL


class Geometry(RDFModel):
    """
    Geometry class for GeoSPARQL Geometry specification
    """

    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://docs.ogc.org/is/22-047r1/22-047r1.html",
            "$namespace": str(GEOSPARQL),
            "$IRI": GEOSPARQL.Geometry,
            "$prefix": "geo",
        }
    )

    dimension: int = Field(
        default=None,
        description="The topological dimension of this geometric object, which must be less than or equal to the "
        "coordinate dimension. In non-homogeneous collections, this is the largest topological dimension "
        "of the contained objects.",
        json_schema_extra=dict(rdf_term=GEOSPARQL.dimension, rdf_type="xsd:integer"),
    )
    coordinateDimension: int = Field(
        default=None,
        description="The number of measurements or axes needed to describe the position of this Geometry in a "
        "coordinate system.",
        json_schema_extra=dict(
            rdf_term=GEOSPARQL.coordinateDimension, rdf_type="xsd:integer"
        ),
    )
    spatialDimension: int = Field(
        default=None,
        description="The number of measurements or axes needed to describe the spatial position of this Geometry in "
        "a coordinate system.",
        json_schema_extra=dict(
            rdf_term=GEOSPARQL.spatialDimension, rdf_type="xsd:integer"
        ),
    )
    hasSpatialResolution: AnyHttpUrl = Field(
        default=None,
        description="The spatial resolution of a Geometry",
        json_schema_extra=dict(rdf_term=GEOSPARQL.hasSpatialResolution, rdf_type="uri"),
    )
    hasMetricSpatialResolution: float = Field(
        default=None,
        description="The spatial resolution of a Geometry in meters.",
        json_schema_extra=dict(
            rdf_term=GEOSPARQL.hasMetricSpatialResolution, rdf_type="xsd:double"
        ),
    )
    hasSpatialAccuracy: AnyHttpUrl = Field(
        default=None,
        description="The positional accuracy of the coordinates of a Geometry",
        json_schema_extra=dict(rdf_term=GEOSPARQL.hasSpatialAccuracy, rdf_type="uri"),
    )
    hasMetricSpatialAccuracy: float = Field(
        default=None,
        description="The positional accuracy of the coordinates of a Geometry in meters.",
        json_schema_extra=dict(
            rdf_term=GEOSPARQL.hasMetricSpatialAccuracy, rdf_type="xsd:double"
        ),
    )
    isEmpty: bool = Field(
        default=None,
        description="(true) if this geometric object is the empty Geometry. If true, then this geometric object "
        "represents the empty point set for the coordinate space.",
        json_schema_extra=dict(rdf_term=GEOSPARQL.isEmpty, rdf_type="xsd:boolean"),
    )
    isSimple: bool = Field(
        default=None,
        description="(true) if this geometric object has no anomalous geometric points, such as self intersection or "
        "self tangency.",
        json_schema_extra=dict(rdf_term=GEOSPARQL.isSimple, rdf_type="xsd:boolean"),
    )
    hasSerialization: Union[str, LiteralField] = Field(
        default=None,
        description="Connects a Geometry object with its text-based serialization.",
        json_schema_extra=dict(
            rdf_term=GEOSPARQL.hasSerialization, rdf_type="rdfs_literal"
        ),
    )
