from enum import Enum
from pathlib import Path
from typing import Dict, List, Union

from pydantic import AnyHttpUrl, ConfigDict, Field
from rdflib.namespace import DCAT, DCTERMS, PROV

from intersect_sdl.rdf import LiteralField
from intersect_sdl.models.gis import Location
from intersect_sdl.namespaces import FREQ, DCATv3
from intersect_sdl.models.prov import Activity
from intersect_sdl.models.rdf_time import PeriodOfTime

from .dcat_resource import DCATResource


class Frequency(Enum):
    triennial = FREQ.triennial
    biennial = FREQ.biennial
    annual = FREQ.annual
    semiannual = FREQ.semiannual
    threeTimesAYear = FREQ.threeTimesAYear
    quarterly = FREQ.quarterly
    bimonthly = FREQ.bimonthly
    monthly = FREQ.monthly
    semimonthly = FREQ.semimonthly
    biweekly = FREQ.biweekly
    threeTimesAMonth = FREQ.threeTimesAMonth
    weekly = FREQ.weekly
    semiweekly = FREQ.semiweekly
    threeTimesAWeek = FREQ.threeTimesAWeek
    daily = FREQ.daily
    continuous = FREQ.continuous
    irregular = FREQ.irregular


class DCATDataset(DCATResource):
    model_config = ConfigDict(
        json_schema_extra={
            "$ontology": "https://www.w3.org/TR/vocab-dcat-3/",
            "$namespace": str(DCAT),
            "$IRI": DCAT.Dataset,
            "$prefix": "dcat",
        }
    )

    distribution: List[AnyHttpUrl] = Field(
        default=None,
        description="An available distribution of the dataset.",
        json_schema_extra={"rdf_term": DCAT.distribution, "rdf_type": "uri"},
    )
    temporal_coverage: List[PeriodOfTime] = Field(
        default=None,
        description="The temporal period that the dataset covers.",
        json_schema_extra={
            "rdf_term": DCTERMS.temporal,
            "rdf_type": DCTERMS.PeriodOfTime,
        },
    )
    frequency: Union[AnyHttpUrl, Frequency] = Field(
        default=None,
        description="The frequency at which a dataset is published.",
        json_schema_extra={"rdf_term": DCTERMS.accrualPeriodicity, "rdf_type": "uri"},
    )
    in_series: List[AnyHttpUrl] = Field(
        default=None,
        description="A dataset series of which the dataset is part.",
        json_schema_extra={"rdf_term": DCATv3.inSeries, "rdf_type": "uri"},
    )
    spatial: List[Union[AnyHttpUrl, Location]] = Field(
        default=None,
        description="The geographical area covered by the dataset.",
        json_schema_extra={"rdf_term": DCTERMS.spatial, "rdf_type": "uri"},
    )

    spatial_resolution: List[float] = Field(
        default=None,
        description="Minimum spatial separation resolvable in a dataset, "
        "measured in meters.",
        json_schema_extra={
            "rdf_term": DCAT.spatialResolutionInMeters,
            "rdf_type": "xsd:decimal",
        },
    )

    temporal_resolution: List[Union[str, LiteralField]] = Field(
        default=None,
        description="Minimum time period resolvable in the dataset.",
        json_schema_extra={
            "rdf_term": DCAT.temporalResolution,
            "rdf_type": "xsd:duration",
        },
    )

    was_generated_by: List[Union[AnyHttpUrl, Activity]] = Field(
        default=None,
        description="""An activity that generated, or provides the
                    business context for, the creation of the dataset.""",
        json_schema_extra={"rdf_term": PROV.wasGeneratedBy, "rdf_type": "uri"},
    )
