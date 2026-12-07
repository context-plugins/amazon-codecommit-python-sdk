from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreatePullRequestApprovalRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreatePullRequestApprovalRuleError:
    def map(self, status_code: int, content: bytes) -> CreatePullRequestApprovalRuleErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_pull_request_approval_rule_error_mapper: Final[
    ErrorMapper[CreatePullRequestApprovalRuleErrorBody]
] = _CreatePullRequestApprovalRuleError()
