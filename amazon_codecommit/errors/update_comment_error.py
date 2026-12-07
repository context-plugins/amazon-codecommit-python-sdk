from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateCommentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateCommentError:
    def map(self, status_code: int, content: bytes) -> UpdateCommentErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_comment_error_mapper: Final[ErrorMapper[UpdateCommentErrorBody]] = _UpdateCommentError()
