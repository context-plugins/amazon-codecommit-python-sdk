from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListRepositoriesForApprovalRuleTemplateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListRepositoriesForApprovalRuleTemplateError:
    def map(self, status_code: int, content: bytes) -> ListRepositoriesForApprovalRuleTemplateErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_repositories_for_approval_rule_template_error_mapper: Final[
    ErrorMapper[ListRepositoriesForApprovalRuleTemplateErrorBody]
] = _ListRepositoriesForApprovalRuleTemplateError()
