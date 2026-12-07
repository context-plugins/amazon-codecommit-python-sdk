from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCommentsForComparedCommitErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCommentsForComparedCommitError:
    def map(self, status_code: int, content: bytes) -> GetCommentsForComparedCommitErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_comments_for_compared_commit_error_mapper: Final[
    ErrorMapper[GetCommentsForComparedCommitErrorBody]
] = _GetCommentsForComparedCommitError()
