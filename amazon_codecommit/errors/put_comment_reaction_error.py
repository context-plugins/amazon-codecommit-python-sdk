from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutCommentReactionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutCommentReactionError:
    def map(self, status_code: int, content: bytes) -> PutCommentReactionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_comment_reaction_error_mapper: Final[ErrorMapper[PutCommentReactionErrorBody]] = _PutCommentReactionError()
