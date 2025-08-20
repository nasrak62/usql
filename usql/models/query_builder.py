from typing import Any, Dict, List, Tuple

from usql.models.connection import Connection


class QueryBuilder:
    def __init__(self, connection: Connection):
        self.connection = connection
        self.table = None
        self.selected_columns = set()
        self.where_data = {}

    def select(self, *columns: str) -> "QueryBuilder":
        if not columns:
            return self

        for column in columns:
            self.selected_columns.add(column)

        return self

    def from_table(self, table_name: str) -> "QueryBuilder":
        self.table = table_name

        return self

    def where(self, data: dict) -> "QueryBuilder":
        if not isinstance(data, dict):
            raise Exception("Wrong where values")

        self.where_data = {**self.where_data, **data}

        return self

    def _build_query(self) -> Tuple[str, List[Any]]:
        params = []
        query = ""

        return query, params

    def query_as_str(self) -> str:
        query, params = self._build_query()

        return self.connection.query_as_str(query, params)

    def execute(self) -> List[Dict[str, Any]]:
        query, params = self._build_query()

        return self.connection.query(query, params)
