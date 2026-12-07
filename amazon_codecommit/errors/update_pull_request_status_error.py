from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdatePullRequestStatusErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdatePullRequestStatusError:
    def map(self, status_code: int, content: bytes) -> UpdatePullRequestStatusErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_pull_request_status_error_mapper: Final[
    ErrorMapper[UpdatePullRequestStatusErrorBody]
] = _UpdatePullRequestStatusError()
