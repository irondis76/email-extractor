from typing import Generic, TypeVar


TEntity = TypeVar("TEntity")


class BaseRepository(Generic[TEntity]):
    def get_by_id(self, entity_id: str) -> TEntity | None:
        raise NotImplementedError
