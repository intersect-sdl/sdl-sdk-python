
from pathlib import Path

from pydantic import ConfigDict

from intersect_sdl.namespaces import DCATv3

from .dcat_dataset import DCATDataset


class DatasetSeries(DCATDataset):
    """A collection of datasets that are published separately, but share some characteristics that group them"""
    model_config = ConfigDict(title=DCATv3.DatasetSeries,
                              json_schema_extra={
                                  "$ontology": "https://www.w3.org/TR/vocab-dcat-3/",
                                  "$namespace": str(DCATv3),
                                  "$IRI": DCATv3.DatasetSeries,
                                  "$prefix": "dcat"
                              }
                              )
