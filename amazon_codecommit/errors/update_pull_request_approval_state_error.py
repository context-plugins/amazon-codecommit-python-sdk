from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdatePullRequestApprovalStateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdatePullRequestApprovalStateError:
    def map(self, status_code: int, content: bytes) -> UpdatePullRequestApprovalStateErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_pull_request_approval_state_error_mapper: Final[
    ErrorMapper[UpdatePullRequestApprovalStateErrorBody]
] = _UpdatePullRequestApprovalStateError()
