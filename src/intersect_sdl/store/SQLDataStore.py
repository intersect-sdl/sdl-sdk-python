from typing import Any, List, Dict
from sqlalchemy import (
    create_engine,
    Table,
    MetaData,
    select,
    update as sa_update,
    delete as sa_delete,
)
from sqlalchemy.orm import sessionmaker
from .capabilities import TableStore


class SQLDataStore(TableStore):
    """
    SQLDataStore implements the TableStore capability for relational databases.

    This class uses SQLAlchemy to provide high-level operations for inserting,
    retrieving, updating, and deleting records in relational database tables.
    """

    def __init__(self, database_url: str):
        """Create a new ``SQLDataStore``.

        Parameters
        ----------
        database_url : str
            SQLAlchemy compatible database URL.
        """
        self.engine = create_engine(database_url)
        self.metadata = MetaData(bind=self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def insert(self, table: str, record: Dict[str, Any]) -> Any:
        """
        Insert a record into a specified table and return an identifier.

        Parameters
        ----------
        table : str
            The name of the database table.
        record : Dict[str, Any]
            The record to insert.

        Returns
        -------
        Any
            The inserted record's identifier.
        """
        table_obj = Table(table, self.metadata, autoload_with=self.engine)
        with self.engine.begin() as conn:
            result = conn.execute(table_obj.insert().values(**record))
            return result.inserted_primary_key

    def select(
        self, table: str, filters: Dict[str, Any] = None
    ) -> List[Dict[str, Any]]:
        """
        Retrieve records from a specified table matching optional filters.

        Parameters
        ----------
        table : str
            The name of the database table.
        filters : Dict[str, Any], optional
            Filters to apply to the query.

        Returns
        -------
        List[Dict[str, Any]]
            A list of records matching the filters.
        """
        table_obj = Table(table, self.metadata, autoload_with=self.engine)
        query = select(table_obj)
        if filters:
            for key, value in filters.items():
                query = query.where(table_obj.c[key] == value)
        with self.engine.begin() as conn:
            result = conn.execute(query)
            return [dict(row._mapping) for row in result]

    def update_record(
        self, table: str, record_id: Any, updates: Dict[str, Any]
    ) -> None:
        """
        Update a record in a table given its identifier and update fields.

        Parameters
        ----------
        table : str
            The name of the database table.
        record_id : Any
            The identifier of the record to update.
        updates : Dict[str, Any]
            The fields to update.
        """
        table_obj = Table(table, self.metadata, autoload_with=self.engine)
        with self.engine.begin() as conn:
            conn.execute(
                sa_update(table_obj)
                .where(table_obj.c.id == record_id)
                .values(**updates)
            )

    def delete_record(self, table: str, record_id: Any) -> None:
        """
        Delete a record from a specified table by its identifier.

        Parameters
        ----------
        table : str
            The name of the database table.
        record_id : Any
            The identifier of the record to delete.
        """
        table_obj = Table(table, self.metadata, autoload_with=self.engine)
        with self.engine.begin() as conn:
            conn.execute(sa_delete(table_obj).where(table_obj.c.id == record_id))
