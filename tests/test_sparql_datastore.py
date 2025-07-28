import sys
import types
import importlib
from types import ModuleType
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


def _install_fake_rdflib(monkeypatch):
    class FakeGraph:
        def __init__(self, store=None):
            self.store = store
        def query(self, q):
            return q
        def update(self, q):
            pass
        def add(self, triple):
            pass

    sparqlstore = ModuleType("sparqlstore")
    class FakeSPARQLStore:
        def __init__(self, *args, **kwargs):
            pass
    class FakeSPARQLUpdateStore:
        def __init__(self, *args, **kwargs):
            pass
    sparqlstore.SPARQLStore = FakeSPARQLStore
    sparqlstore.SPARQLUpdateStore = FakeSPARQLUpdateStore

    rdflib_mod = ModuleType("rdflib")
    rdflib_mod.Graph = FakeGraph
    plugins_mod = ModuleType("plugins")
    stores_mod = ModuleType("stores")
    stores_mod.sparqlstore = sparqlstore
    plugins_mod.stores = stores_mod
    rdflib_mod.plugins = plugins_mod

    monkeypatch.setitem(sys.modules, "rdflib", rdflib_mod)
    monkeypatch.setitem(sys.modules, "rdflib.plugins", plugins_mod)
    monkeypatch.setitem(sys.modules, "rdflib.plugins.stores", stores_mod)
    monkeypatch.setitem(sys.modules, "rdflib.plugins.stores.sparqlstore", sparqlstore)


def test_batch_update_executes(monkeypatch):
    _install_fake_rdflib(monkeypatch)
    module = importlib.import_module("intersect_sdl.store.SPARQLDataStore")
    SPARQLDataStore = module.SPARQLDataStore
    ds = SPARQLDataStore("qe", "ue")
    executed = []
    monkeypatch.setattr(ds, "update", lambda q: executed.append(q))
    with ds as store:
        store.batch_update("INSERT 1")
        store.batch_update("INSERT 2")
    assert executed == ["INSERT 1", "INSERT 2"]
    assert ds._batch_updates == []
