from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeletePullRequestApprovalRuleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeletePullRequestApprovalRuleError:
    def map(self, status_code: int, content: bytes) -> DeletePullRequestApprovalRuleErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_pull_request_approval_rule_error_mapper: Final[
    ErrorMapper[DeletePullRequestApprovalRuleErrorBody]
] = _DeletePullRequestApprovalRuleError()
