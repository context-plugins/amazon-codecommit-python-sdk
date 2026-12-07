from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPullRequestsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPullRequestsError:
    def map(self, status_code: int, content: bytes) -> ListPullRequestsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_pull_requests_error_mapper: Final[ErrorMapper[ListPullRequestsErrorBody]] = _ListPullRequestsError()
