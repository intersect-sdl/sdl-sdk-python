from typing import Optional
from .capabilities import (
    GraphStore,
    ObjectStore,
    TableStore,
    DocumentStore,
)


class StoreManager:
    """
    StoreManager orchestrates access to different data stores in SDL.

    This class aggregates various store capabilities like RDF graph stores,
    object storage, relational table stores, and document stores. It provides
    a unified interface for SDL services to access the correct store instance
    for their needs, without being tightly coupled to specific implementations.

    Attributes
    ----------
    rdf_store : Optional[GraphStore]
        An RDF-capable store for linked data operations (e.g., SPARQLDataStore).
    object_store : Optional[ObjectStore]
        An object store for file and binary object management (e.g., MinIOStore).
    table_store : Optional[TableStore]
        A relational store for structured data (e.g., SQLDataStore).
    document_store : Optional[DocumentStore]
        A document-oriented store for NoSQL document data (e.g., MongoDBDataStore).

    Examples
    --------
    >>> rdf_store = SPARQLDataStore(query_endpoint, update_endpoint)
    >>> object_store = MinIOStore(endpoint, access_key, secret_key)
    >>> table_store = SQLDataStore(database_url)
    >>> document_store = MongoDBDataStore(uri, database)

    >>> manager = StoreManager(
    ...     rdf_store=rdf_store,
    ...     object_store=object_store,
    ...     table_store=table_store,
    ...     document_store=document_store
    ... )

    # Query RDF store
    >>> result = manager.rdf_store.query("SELECT * WHERE { ?s ?p ?o }")

    # Upload a file to object storage
    >>> key = manager.object_store.upload("bucket", "path/to/file.txt")

    # Insert a record into SQL database
    >>> manager.table_store.insert("users", {"name": "Alice"})

    # Insert a document into MongoDB
    >>> manager.document_store.insert_document("collection", {"key": "value"})
    """

    def __init__(
        self,
        rdf_store: Optional[GraphStore] = None,
        object_store: Optional[ObjectStore] = None,
        table_store: Optional[TableStore] = None,
        document_store: Optional[DocumentStore] = None,
    ):
        """Create a new ``StoreManager`` instance.

        Parameters
        ----------
        rdf_store : Optional[GraphStore]
            Store implementation used for RDF operations.
        object_store : Optional[ObjectStore]
            Store implementation used for file/binary objects.
        table_store : Optional[TableStore]
            Store implementation used for relational tables.
        document_store : Optional[DocumentStore]
            Store implementation used for document oriented data.
        """
        self.rdf_store = rdf_store
        self.object_store = object_store
        self.table_store = table_store
        self.document_store = document_store

    def has_rdf_store(self) -> bool:
        """Return True if an RDF store is configured."""
        return self.rdf_store is not None

    def has_object_store(self) -> bool:
        """Return True if an object store is configured."""
        return self.object_store is not None

    def has_table_store(self) -> bool:
        """Return True if a relational table store is configured."""
        return self.table_store is not None

    def has_document_store(self) -> bool:
        """Return True if a document store is configured."""
        return self.document_store is not None
