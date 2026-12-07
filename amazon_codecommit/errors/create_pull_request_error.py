from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreatePullRequestErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreatePullRequestError:
    def map(self, status_code: int, content: bytes) -> CreatePullRequestErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_pull_request_error_mapper: Final[ErrorMapper[CreatePullRequestErrorBody]] = _CreatePullRequestError()
