# Copyright 2024 Stichting Health-RI
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from pathlib import Path
from typing import Union

from pydantic import ConfigDict, Field, field_validator
from rdflib import DCAT, DCTERMS

from intersect_sdl.rdf import LiteralField, RDFModel
from intersect_sdl.namespaces import LOCN
from intersect_sdl.models.validator import forceLiteralField

from .geometry import Geometry


class Location(RDFModel):
    """A spatial region or named place."""

    model_config = ConfigDict(
        title=DCTERMS.Location,
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/vocab-dcat-3/",
            "$namespace": str(DCTERMS),
            "$IRI": DCTERMS.Location,
            "$prefix": "dcterms",
        },
    )

    geometry: Union[LiteralField, Geometry] = Field(
        default=None,
        description="Associates a spatial thing [SDW-BP] with a corresponding geometry.",
        json_schema_extra=dict(rdf_term=LOCN.geometry, rdf_type="geosparql:wktLiteral", bind_namespace=("locn", str(LOCN))),
    )
    bounding_box: Union[LiteralField, str] = Field(
        default=None,
        description="The geographic bounding box of a spatial thing [SDW-BP].",
        json_schema_extra=dict(rdf_term=DCAT.bbox, rdf_type="rdfs_literal"),
    )
    centroid: LiteralField = Field(
        default=None,
        description="The geographic center (centroid) of a spatial thing [SDW-BP].",
        json_schema_extra=dict(rdf_term=DCAT.centroid, rdf_type="geosparql:wktLiteral"),
    )

    @field_validator("geometry", "centroid", mode="before")
    @classmethod
    def convert_to_literal(cls, value: Union[str, LiteralField]) -> LiteralField:
        return forceLiteralField(value)
