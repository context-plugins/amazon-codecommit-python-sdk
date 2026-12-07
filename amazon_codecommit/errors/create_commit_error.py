from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateCommitErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateCommitError:
    def map(self, status_code: int, content: bytes) -> CreateCommitErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_commit_error_mapper: Final[ErrorMapper[CreateCommitErrorBody]] = _CreateCommitError()
