import dataclasses
from typing import Type

from MySQLdb.cursors import DictCursor


@dataclasses.dataclass
class ConnectionOptions:
    port: int
    host: str
    user: str
    database: str
    password: str | None = None
    connect_timeout: int | None = None
    cursorclass: Type[DictCursor] = DictCursor

    def to_dict(self) -> dict:
        data = {}

        for key, value in dataclasses.asdict(self).items():
            if value is not None:
                data[key] = value

        return data
