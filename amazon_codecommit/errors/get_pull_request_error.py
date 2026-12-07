from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPullRequestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPullRequestError:
    def map(self, status_code: int, content: bytes) -> GetPullRequestErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_pull_request_error_mapper: Final[ErrorMapper[GetPullRequestErrorBody]] = _GetPullRequestError()
