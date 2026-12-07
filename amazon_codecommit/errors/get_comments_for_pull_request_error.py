from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetCommentsForPullRequestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetCommentsForPullRequestError:
    def map(self, status_code: int, content: bytes) -> GetCommentsForPullRequestErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_comments_for_pull_request_error_mapper: Final[
    ErrorMapper[GetCommentsForPullRequestErrorBody]
] = _GetCommentsForPullRequestError()
