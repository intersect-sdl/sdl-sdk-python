from typing import Optional, List, Any
from rdflib.plugins.stores.sparqlstore import SPARQLStore, SPARQLUpdateStore
from rdflib import Graph
from .capabilities.capabilities import Queryable, Updatable, GraphStore


class SPARQLDataStore(Queryable, Updatable, GraphStore):
    """
    A wrapper around RDFLib's SPARQLStore and SPARQLUpdateStore
    providing a unified interface for querying and updating RDF data
    in a SPARQL endpoint.

    This class abstracts away the need to manually open and manage
    separate stores for read and write operations in different SDL
    microservices.

    Attributes
    ----------
    query_store : SPARQLStore
        Store used for executing read-only queries.
    update_store : SPARQLUpdateStore
        Store used for executing update operations (INSERT, DELETE, CLEAR).

    Parameters
    ----------
    query_endpoint : str
        The SPARQL endpoint URL for executing queries.
    update_endpoint : Optional[str]
        The SPARQL endpoint URL for update operations. If not provided,
        the query endpoint will be used for updates as well.
    """

    def __init__(
        self, query_endpoint: str, update_endpoint: Optional[str] = None
    ) -> None:
        """Initialize the datastore with SPARQL endpoints."""
        self.query_store: SPARQLStore = SPARQLStore(endpoint=query_endpoint)
        self.update_store: SPARQLUpdateStore = SPARQLUpdateStore(
            query_endpoint=query_endpoint,
            update_endpoint=update_endpoint or query_endpoint,
        )
        self._batch_updates: List[str] = []

    def __enter__(self) -> "SPARQLDataStore":
        """
        Enter the runtime context for the SPARQLDataStore.

        Returns
        -------
        SPARQLDataStore
            The datastore instance, ready for read/write operations.
        """
        self._batch_updates = []
        return self

    def __exit__(
        self,
        exc_type: Optional[type],
        exc_value: Optional[BaseException],
        traceback: Optional[Any],
    ) -> bool:
        """
        Exit the runtime context, applying any batched updates if no errors occurred.

        Parameters
        ----------
        exc_type : Optional[type]
            The exception type (if any) raised within the context block.
        exc_value : Optional[BaseException]
            The exception instance (if any).
        traceback : Optional[Any]
            The traceback object (if any).

        Returns
        -------
        bool
            False to allow exceptions to propagate.
        """
        if exc_type is None:
            for update_query in self._batch_updates:
                self.update(update_query)
        self._batch_updates = []
        return False

    def query(self, query_str: str) -> Any:
        """
        Execute a SPARQL SELECT or ASK query.

        Parameters
        ----------
        sparql_query : str
            A valid SPARQL query string.

        Returns
        -------
        Any
            Query results as an RDFLib result set.
        """
        graph: Graph = Graph(store=self.query_store)
        return graph.query(query_str)

    def update(self, update_query: str) -> None:
        """
        Execute a SPARQL UPDATE query (INSERT/DELETE).

        Parameters
        ----------
        sparql_update : str
            A valid SPARQL update statement.

        Raises
        ------
        RuntimeError
            If no update store is configured.
        """
        if not self.update_store:
            raise RuntimeError("No update store configured")
        graph: Graph = Graph(store=self.update_store)
        graph.update(update_query)

    def add_graph(self, graph: Graph) -> None:
        """
        Add RDF triples from another Graph to the store.

        Parameters
        ----------
        rdf_graph : Graph
            An RDFLib Graph containing triples to insert.
        """
        if not self.update_store:
            raise RuntimeError("No update store configured")
        target_graph: Graph = Graph(store=self.update_store)
        for triple in graph:
            target_graph.add(triple)

    def clear_graph(self, graph_uri: str) -> None:
        """
        Clear all triples from a named graph.

        Parameters
        ----------
        graph_uri : str
            The URI of the named graph to clear.
        """
        self.update(f"CLEAR GRAPH <{graph_uri}>")

    def delete(self, sparql_delete: str) -> None:
        """
        Execute a SPARQL DELETE query.

        Parameters
        ----------
        sparql_delete : str
            A valid SPARQL delete statement.
        """
        self.update(sparql_delete)

    def batch_update(self, sparql_update: str) -> None:
        """
        Add an update to the current batch instead of executing it immediately.

        Parameters
        ----------
        sparql_update : str
            A SPARQL update statement to queue for later execution.
        """
        self._batch_updates.append(sparql_update)
