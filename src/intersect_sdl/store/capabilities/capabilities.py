from abc import ABC, abstractmethod
from typing import Any, List, Dict
from rdflib import Graph


class Queryable(ABC):
    """
    Capability interface for stores that can execute queries.

    Implement this interface in stores that support read-only or
    read/write query operations (e.g., SPARQL, SQL).
    """

    @abstractmethod
    def query(self, query_str: str) -> Any:
        """Execute a query string and return results."""
        pass


class Updatable(ABC):
    """
    Capability interface for stores that support update operations.

    Implement this interface in stores that allow data modifications
    using update queries.
    """

    @abstractmethod
    def update(self, update_query: str) -> None:
        """Execute an update query (INSERT/DELETE)."""
        pass


class GraphStore(ABC):
    """
    Capability interface for RDF graph operations.

    Implement this interface in stores that work with RDF triples and
    support adding or clearing graphs.
    """

    @abstractmethod
    def add_graph(self, graph: Graph) -> None:
        """Add RDF triples from another Graph to the store."""
        pass

    @abstractmethod
    def clear_graph(self, graph_uri: str) -> None:
        """Clear all triples from a named graph."""
        pass


class ObjectStore(ABC):
    """
    Capability interface for object storage systems.

    Implement this interface in stores that support managing files or
    binary objects, like S3 or MinIO.
    """

    @abstractmethod
    def upload(self, bucket: str, file_path: str) -> str:
        """Upload a file to a bucket and return its key or URL."""
        pass

    @abstractmethod
    def download(self, bucket: str, file_key: str) -> bytes:
        """Download a file by key from a bucket."""
        pass

    @abstractmethod
    def list_objects(self, bucket: str, prefix: str = "") -> Any:
        """List objects in a bucket with an optional prefix."""
        pass

    @abstractmethod
    def delete(self, bucket: str, file_key: str) -> None:
        """Delete an object by key from a bucket."""
        pass


class TableStore(ABC):
    """
    Capability interface for relational database table storage systems.
    """

    @abstractmethod
    def insert(self, table: str, record: Dict[str, Any]) -> Any:
        pass

    @abstractmethod
    def select(
        self, table: str, filters: Dict[str, Any] | None = None
    ) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def update_record(
        self, table: str, record_id: Any, updates: Dict[str, Any]
    ) -> None:
        pass

    @abstractmethod
    def delete_record(self, table: str, record_id: Any) -> None:
        pass


class DocumentStore(ABC):
    """
    Capability interface for document-oriented database systems.
    """

    @abstractmethod
    def insert_document(self, collection: str, document: Dict[str, Any]) -> Any:
        pass

    @abstractmethod
    def find_documents(
        self, collection: str, query: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def update_document(
        self, collection: str, document_id: Any, updates: Dict[str, Any]
    ) -> None:
        pass

    @abstractmethod
    def delete_document(self, collection: str, document_id: Any) -> None:
        pass
