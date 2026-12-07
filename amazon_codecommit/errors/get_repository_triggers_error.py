from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRepositoryTriggersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRepositoryTriggersError:
    def map(self, status_code: int, content: bytes) -> GetRepositoryTriggersErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_repository_triggers_error_mapper: Final[ErrorMapper[GetRepositoryTriggersErrorBody]] = _GetRepositoryTriggersError()
