from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteCommentContentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteCommentContentError:
    def map(self, status_code: int, content: bytes) -> DeleteCommentContentErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_comment_content_error_mapper: Final[ErrorMapper[DeleteCommentContentErrorBody]] = _DeleteCommentContentError()
