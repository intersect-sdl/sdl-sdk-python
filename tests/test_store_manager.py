import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

# "capabilities" module requires ``rdflib`` for type hints. Provide a stub to
# avoid import errors when the dependency is not available.
import types

sys.modules.setdefault("rdflib", types.ModuleType("rdflib")).Graph = object

from intersect_sdl.store.SDLStoreManager import StoreManager


class Dummy:
    pass


def test_store_manager_flags():
    manager = StoreManager(rdf_store=Dummy())
    assert manager.has_rdf_store()
    assert not manager.has_object_store()
    assert not manager.has_table_store()
    assert not manager.has_document_store()


def test_store_manager_attributes():
    rdf = Dummy()
    obj = Dummy()
    table = Dummy()
    doc = Dummy()
    manager = StoreManager(
        rdf_store=rdf, object_store=obj, table_store=table, document_store=doc
    )
    assert manager.rdf_store is rdf
    assert manager.object_store is obj
    assert manager.table_store is table
    assert manager.document_store is doc
