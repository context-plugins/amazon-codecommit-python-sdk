from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCommitErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCommitError:
    def map(self, status_code: int, content: bytes) -> GetCommitErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_commit_error_mapper: Final[ErrorMapper[GetCommitErrorBody]] = _GetCommitError()
