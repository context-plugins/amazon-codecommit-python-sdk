from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OverridePullRequestApprovalRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OverridePullRequestApprovalRulesError:
    def map(self, status_code: int, content: bytes) -> OverridePullRequestApprovalRulesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


override_pull_request_approval_rules_error_mapper: Final[
    ErrorMapper[OverridePullRequestApprovalRulesErrorBody]
] = _OverridePullRequestApprovalRulesError()
