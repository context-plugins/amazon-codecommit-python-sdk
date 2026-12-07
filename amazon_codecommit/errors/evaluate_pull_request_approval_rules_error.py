from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

EvaluatePullRequestApprovalRulesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _EvaluatePullRequestApprovalRulesError:
    def map(self, status_code: int, content: bytes) -> EvaluatePullRequestApprovalRulesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


evaluate_pull_request_approval_rules_error_mapper: Final[
    ErrorMapper[EvaluatePullRequestApprovalRulesErrorBody]
] = _EvaluatePullRequestApprovalRulesError()
