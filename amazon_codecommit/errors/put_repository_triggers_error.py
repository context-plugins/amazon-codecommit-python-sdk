from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutRepositoryTriggersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutRepositoryTriggersError:
    def map(self, status_code: int, content: bytes) -> PutRepositoryTriggersErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_repository_triggers_error_mapper: Final[ErrorMapper[PutRepositoryTriggersErrorBody]] = _PutRepositoryTriggersError()
