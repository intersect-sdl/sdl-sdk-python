from typing import Any, List, Dict
from pymongo import MongoClient
from .capabilities import DocumentStore


class MongoDBDataStore(DocumentStore):
    """
    MongoDBDataStore implements the DocumentStore capability for document-oriented databases.

    This class wraps PyMongo to provide high-level operations for inserting,
    retrieving, updating, and deleting JSON-like documents in MongoDB collections.
    """

    def __init__(self, uri: str, database: str):
        """Create a new ``MongoDBDataStore`` instance.

        Parameters
        ----------
        uri : str
            MongoDB connection URI.
        database : str
            The name of the database to use.
        """
        self.client = MongoClient(uri)
        self.db = self.client[database]

    def insert_document(self, collection: str, document: Dict[str, Any]) -> Any:
        """
        Insert a new document into a collection and return its identifier.

        Parameters
        ----------
        collection : str
            The name of the MongoDB collection.
        document : Dict[str, Any]
            The document to insert.

        Returns
        -------
        Any
            The inserted document's identifier.
        """
        result = self.db[collection].insert_one(document)
        return result.inserted_id

    def find_documents(
        self, collection: str, query: Dict[str, Any]
    ) -> List[Dict[str, Any]]:
        """
        Find documents in a collection matching a query filter.

        Parameters
        ----------
        collection : str
            The name of the MongoDB collection.
        query : Dict[str, Any]
            The query filter.

        Returns
        -------
        List[Dict[str, Any]]
            A list of documents matching the query.
        """
        return list(self.db[collection].find(query))

    def update_document(
        self, collection: str, document_id: Any, updates: Dict[str, Any]
    ) -> None:
        """
        Update a document in a collection by its identifier.

        Parameters
        ----------
        collection : str
            The name of the MongoDB collection.
        document_id : Any
            The identifier of the document to update.
        updates : Dict[str, Any]
            The fields to update.
        """
        self.db[collection].update_one({"_id": document_id}, {"$set": updates})

    def delete_document(self, collection: str, document_id: Any) -> None:
        """
        Delete a document from a collection by its identifier.

        Parameters
        ----------
        collection : str
            The name of the MongoDB collection.
        document_id : Any
            The identifier of the document to delete.
        """
        self.db[collection].delete_one({"_id": document_id})
