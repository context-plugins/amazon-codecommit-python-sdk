from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCommentReactionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCommentReactionsError:
    def map(self, status_code: int, content: bytes) -> GetCommentReactionsErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_comment_reactions_error_mapper: Final[ErrorMapper[GetCommentReactionsErrorBody]] = _GetCommentReactionsError()
