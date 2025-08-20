from contextlib import contextmanager
from typing import Any, Dict, List, cast

from MySQLdb.connections import Connection as OriginalConnection
from MySQLdb.cursors import Cursor

from usql.models.connection_options import ConnectionOptions


class Connection:
    def __init__(self, config: ConnectionOptions, engine: str = "mysql"):
        if not isinstance(config, ConnectionOptions):
            raise Exception("Bad config value")

        self.connection = OriginalConnection(**config.to_dict())

    @contextmanager
    def get_cursor(self, cursor: Cursor | None = None):
        try:
            cursor = cast(Cursor, self.connection.cursor())

            yield cursor

        finally:
            if cursor:
                cursor.close()
                cursor = None

    def query(self, query: str, params: List[Any]) -> List[Dict[str, Any]]:
        with self.get_cursor() as cursor:
            cursor.execute(query, params)

            rows = cursor.fetchall()

            return rows

    def query_as_str(self, query: str, params: List[Any]) -> str:
        with self.get_cursor() as cursor:
            return cursor.mogrify(query, params)
