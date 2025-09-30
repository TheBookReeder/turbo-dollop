import abc
from typing import Any


class DatabaseConnector(abc.ABC):
    """
    An abstract base class that defines the interface for all database connectors.

    This class enforces a common contract for connecting to and disconnecting from
    a data source. It is designed to be used as a context manager to ensure
    that connections are properly closed.
    """

    def __init__(self):
        self.connection: Any = None

    @abc.abstractmethod
    def get_connection(self) -> Any:
        """
        Establish a database connection and return the connection object.

        This method should contain the specific logic for connecting to a
        particular database (e.g., Denodo, SQL Server).
        """
        raise NotImplementedError

    @abc.abstractmethod
    def close_connection(self) -> None:
        """
        Close the active database connection.

        This method should handle the proper disconnection from the database.
        """
        raise NotImplementedError

    def __enter__(self) -> Any:
        """
        Enter the runtime context and return the connection object.

        This allows the connector to be used in a 'with' statement.
        """
        self.connection = self.get_connection()
        return self.connection

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """
        Exit the runtime context and ensure the connection is closed.
        """
        self.close_connection()