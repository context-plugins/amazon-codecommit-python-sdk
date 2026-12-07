from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetPullRequestApprovalStatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetPullRequestApprovalStatesError:
    def map(self, status_code: int, content: bytes) -> GetPullRequestApprovalStatesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_pull_request_approval_states_error_mapper: Final[
    ErrorMapper[GetPullRequestApprovalStatesErrorBody]
] = _GetPullRequestApprovalStatesError()
