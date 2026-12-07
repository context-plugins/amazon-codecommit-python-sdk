from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdatePullRequestApprovalRuleContentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdatePullRequestApprovalRuleContentError:
    def map(self, status_code: int, content: bytes) -> UpdatePullRequestApprovalRuleContentErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_pull_request_approval_rule_content_error_mapper: Final[
    ErrorMapper[UpdatePullRequestApprovalRuleContentErrorBody]
] = _UpdatePullRequestApprovalRuleContentError()
