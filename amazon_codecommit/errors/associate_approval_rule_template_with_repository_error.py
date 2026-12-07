from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AssociateApprovalRuleTemplateWithRepositoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AssociateApprovalRuleTemplateWithRepositoryError:
    def map(self, status_code: int, content: bytes) -> AssociateApprovalRuleTemplateWithRepositoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


associate_approval_rule_template_with_repository_error_mapper: Final[
    ErrorMapper[AssociateApprovalRuleTemplateWithRepositoryErrorBody]
] = _AssociateApprovalRuleTemplateWithRepositoryError()
