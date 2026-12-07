from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PostCommentForPullRequestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PostCommentForPullRequestError:
    def map(self, status_code: int, content: bytes) -> PostCommentForPullRequestErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


post_comment_for_pull_request_error_mapper: Final[
    ErrorMapper[PostCommentForPullRequestErrorBody]
] = _PostCommentForPullRequestError()
