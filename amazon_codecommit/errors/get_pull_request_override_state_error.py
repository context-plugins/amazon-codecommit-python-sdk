from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPullRequestOverrideStateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPullRequestOverrideStateError:
    def map(self, status_code: int, content: bytes) -> GetPullRequestOverrideStateErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_pull_request_override_state_error_mapper: Final[
    ErrorMapper[GetPullRequestOverrideStateErrorBody]
] = _GetPullRequestOverrideStateError()
