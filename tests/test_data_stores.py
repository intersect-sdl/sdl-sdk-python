import sys
import types
import importlib
from types import ModuleType, SimpleNamespace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))


def _stub_rdflib(monkeypatch):
    rdflib_mod = ModuleType("rdflib")
    rdflib_mod.Graph = object
    monkeypatch.setitem(sys.modules, "rdflib", rdflib_mod)


def _install_fake_minio(monkeypatch):
    class FakeResponse:
        def __init__(self, data):
            self._data = data

        def read(self):
            return self._data

        def close(self):
            pass

        def release_conn(self):
            pass

    class FakeMinio:
        def __init__(self, *args, **kwargs):
            self.buckets = {}

        def bucket_exists(self, bucket):
            return bucket in self.buckets

        def make_bucket(self, bucket):
            self.buckets[bucket] = {}

        def fput_object(self, bucket, object_name, file_path):
            self.buckets.setdefault(bucket, {})[object_name] = file_path.encode()

        def get_object(self, bucket, file_key):
            data = self.buckets[bucket][file_key]
            return FakeResponse(data)

        def list_objects(self, bucket, prefix="", recursive=True):
            return [
                SimpleNamespace(object_name=k)
                for k in self.buckets.get(bucket, {})
                if k.startswith(prefix)
            ]

        def remove_object(self, bucket, file_key):
            del self.buckets[bucket][file_key]

    module = ModuleType("minio")
    module.Minio = FakeMinio
    error_mod = ModuleType("error")
    error_mod.S3Error = Exception
    module.error = error_mod
    monkeypatch.setitem(sys.modules, "minio", module)
    monkeypatch.setitem(sys.modules, "minio.error", error_mod)


def _install_fake_pymongo(monkeypatch):
    class FakeCollection:
        def __init__(self):
            self.docs = []

        def insert_one(self, doc):
            self.docs.append(doc.copy())
            return SimpleNamespace(inserted_id=doc.get("_id"))

        def find(self, query):
            return [
                d for d in self.docs if all(d.get(k) == v for k, v in query.items())
            ]

        def update_one(self, filt, update):
            for d in self.docs:
                if d.get("_id") == filt.get("_id"):
                    d.update(update.get("$set", {}))

        def delete_one(self, filt):
            self.docs = [d for d in self.docs if d.get("_id") != filt.get("_id")]

    class FakeDatabase:
        def __init__(self):
            self.collections = {}

        def __getitem__(self, name):
            return self.collections.setdefault(name, FakeCollection())

    class FakeMongoClient:
        def __init__(self, uri):
            self.databases = {}

        def __getitem__(self, name):
            return self.databases.setdefault(name, FakeDatabase())

    pymongo_mod = ModuleType("pymongo")
    pymongo_mod.MongoClient = FakeMongoClient
    monkeypatch.setitem(sys.modules, "pymongo", pymongo_mod)


def _install_fake_sqlalchemy(monkeypatch):
    class FakeColumn:
        def __init__(self, name):
            self.name = name

        def __eq__(self, other):
            return (self.name, other)

    class ColumnContainer(dict):
        def __getitem__(self, key):
            if key not in self:
                self[key] = FakeColumn(key)
            return dict.__getitem__(self, key)

        __getattr__ = __getitem__

    class InsertQuery:
        def __init__(self, table):
            self.table = table
            self.values_data = None

        def values(self, **vals):
            self.values_data = vals
            return self

    class SelectQuery:
        def __init__(self, table):
            self.table = table
            self.filters = []

        def where(self, cond):
            self.filters.append(cond)
            return self

    class UpdateQuery:
        def __init__(self, table):
            self.table = table
            self.filter = None
            self.values_data = None

        def where(self, cond):
            self.filter = cond
            return self

        def values(self, **vals):
            self.values_data = vals
            return self

    class DeleteQuery:
        def __init__(self, table):
            self.table = table
            self.filter = None

        def where(self, cond):
            self.filter = cond
            return self

    class FakeTable:
        def __init__(self, name, metadata, autoload_with=None):
            self.name = name
            self.c = ColumnContainer()

        def insert(self):
            return InsertQuery(self)

    class FakeResult:
        def __init__(self, pk=1):
            self.inserted_primary_key = [pk]

    class FakeConnection:
        def __init__(self):
            self.executed = None

        def execute(self, q):
            self.executed = q
            if isinstance(q, SelectQuery):
                return [SimpleNamespace(_mapping={"id": 1, "a": "b"})]
            if isinstance(q, InsertQuery):
                return FakeResult()
            return None

    class BeginCtx:
        def __init__(self, conn):
            self.conn = conn

        def __enter__(self):
            return self.conn

        def __exit__(self, exc_type, exc, tb):
            pass

    class FakeEngine:
        def __init__(self):
            self.last_conn = None

        def begin(self):
            self.last_conn = FakeConnection()
            return BeginCtx(self.last_conn)

    def create_engine(url):
        return FakeEngine()

    class MetaData:
        def __init__(self, bind=None):
            self.bind = bind

    def sessionmaker(bind=None):
        def session():
            pass

        return session

    sa_mod = ModuleType("sqlalchemy")
    sa_mod.create_engine = create_engine
    sa_mod.Table = FakeTable
    sa_mod.MetaData = MetaData
    sa_mod.select = SelectQuery
    sa_mod.update = lambda table: UpdateQuery(table)
    sa_mod.delete = lambda table: DeleteQuery(table)
    orm_mod = ModuleType("sqlalchemy.orm")
    orm_mod.sessionmaker = sessionmaker
    sa_mod.orm = orm_mod
    monkeypatch.setitem(sys.modules, "sqlalchemy", sa_mod)
    monkeypatch.setitem(sys.modules, "sqlalchemy.orm", orm_mod)


def _install_fake_rdflib(monkeypatch):
    created_graphs = []

    class FakeGraph:
        def __init__(self, store=None, triples=None):
            self.store = store
            self.triples = list(triples or [])
            self.added = []
            created_graphs.append(self)

        def query(self, q):
            return q

        def update(self, q):
            self.last_update = q

        def add(self, triple):
            self.added.append(triple)

        def __iter__(self):
            return iter(self.triples)

    sparqlstore = ModuleType("sparqlstore")
    sparqlstore.SPARQLStore = lambda *a, **k: object()
    sparqlstore.SPARQLUpdateStore = lambda *a, **k: object()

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
    return created_graphs


def test_minio_datastore(monkeypatch):
    _stub_rdflib(monkeypatch)
    _install_fake_minio(monkeypatch)
    module = importlib.import_module("intersect_sdl.store.MinIODataStore")
    store = module.MinIOStore("ep", "ak", "sk", secure=False)
    key = store.upload("bucket", "/tmp/file.txt")
    assert key == "file.txt"
    assert [o.object_name for o in store.list_objects("bucket")] == ["file.txt"]
    assert store.download("bucket", key) == b"/tmp/file.txt"
    store.delete("bucket", key)
    assert list(store.list_objects("bucket")) == []


def test_mongodb_datastore(monkeypatch):
    _stub_rdflib(monkeypatch)
    _install_fake_pymongo(monkeypatch)
    module = importlib.import_module("intersect_sdl.store.MongoDBDataStore")
    ds = module.MongoDBDataStore("uri", "db")
    ds.insert_document("col", {"_id": 1, "a": "b"})
    assert ds.find_documents("col", {"a": "b"}) == [{"_id": 1, "a": "b"}]
    ds.update_document("col", 1, {"a": "c"})
    assert ds.find_documents("col", {"a": "c"}) == [{"_id": 1, "a": "c"}]
    ds.delete_document("col", 1)
    assert ds.find_documents("col", {}) == []


def test_sql_datastore(monkeypatch):
    _stub_rdflib(monkeypatch)
    _install_fake_sqlalchemy(monkeypatch)
    module = importlib.import_module("intersect_sdl.store.SQLDataStore")
    ds = module.SQLDataStore("sqlite://")
    pk = ds.insert("tbl", {"a": 1})
    assert pk == [1]
    ins = ds.engine.last_conn.executed
    assert ins.values_data == {"a": 1}

    ds.select("tbl", {"a": 1})
    sel = ds.engine.last_conn.executed
    assert sel.filters == [("a", 1)]

    ds.update_record("tbl", 1, {"a": 2})
    upd = ds.engine.last_conn.executed
    assert upd.filter == ("id", 1)
    assert upd.values_data == {"a": 2}

    ds.delete_record("tbl", 1)
    dele = ds.engine.last_conn.executed
    assert dele.filter == ("id", 1)


def test_sparql_datastore_operations(monkeypatch):
    created = _install_fake_rdflib(monkeypatch)
    module = importlib.import_module("intersect_sdl.store.SPARQLDataStore")
    module = importlib.reload(module)
    SPARQLDataStore = module.SPARQLDataStore
    ds = SPARQLDataStore("qe", "ue")
    assert ds.query("SELECT") == "SELECT"
    ds.update("UPDATE")
    g_source = sys.modules["rdflib"].Graph(triples=[(1, 2, 3)])
    ds.add_graph(g_source)
    target = created[-1]
    assert target.added == [(1, 2, 3)]
    executed = []
    monkeypatch.setattr(ds, "update", lambda q: executed.append(q))
    ds.clear_graph("g")
    ds.delete("DELETE")
    assert executed == ["CLEAR GRAPH <g>", "DELETE"]
