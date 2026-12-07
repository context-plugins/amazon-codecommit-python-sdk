from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TestRepositoryTriggersErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TestRepositoryTriggersError:
    def map(self, status_code: int, content: bytes) -> TestRepositoryTriggersErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


test_repository_triggers_error_mapper: Final[
    ErrorMapper[TestRepositoryTriggersErrorBody]
] = _TestRepositoryTriggersError()
