from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchGetRepositoriesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchGetRepositoriesError:
    def map(self, status_code: int, content: bytes) -> BatchGetRepositoriesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_get_repositories_error_mapper: Final[ErrorMapper[BatchGetRepositoriesErrorBody]] = _BatchGetRepositoriesError()
