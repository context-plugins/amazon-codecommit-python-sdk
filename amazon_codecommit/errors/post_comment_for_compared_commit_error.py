from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PostCommentForComparedCommitErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PostCommentForComparedCommitError:
    def map(self, status_code: int, content: bytes) -> PostCommentForComparedCommitErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


post_comment_for_compared_commit_error_mapper: Final[
    ErrorMapper[PostCommentForComparedCommitErrorBody]
] = _PostCommentForComparedCommitError()
