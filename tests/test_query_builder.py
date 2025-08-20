from typing import cast

from usql.models.connection import Connection
from usql.models.connection_options import ConnectionOptions
from usql.models.query_builder import QueryBuilder


def test_simple_user_select():
    options = ConnectionOptions(
        port=3306,
        host="127.0.0.1",
        user="saar",
        database=None,
        password="Kuroashi62!",
    )

    connection = Connection(options)
    builder = QueryBuilder(connection)

    actual_query = (
        builder.select("id", "name as t")
        .select("age")
        .from_table("users")
        .where({"id": 5})
        .query_as_str()
    )

    expected_query = """
    SELECT id, name as t, age FROM users WHERE id = 5;
    """

    assert actual_query == expected_query
