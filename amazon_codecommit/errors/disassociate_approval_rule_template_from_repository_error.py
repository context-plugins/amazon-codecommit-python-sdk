from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DisassociateApprovalRuleTemplateFromRepositoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DisassociateApprovalRuleTemplateFromRepositoryError:
    def map(self, status_code: int, content: bytes) -> DisassociateApprovalRuleTemplateFromRepositoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


disassociate_approval_rule_template_from_repository_error_mapper: Final[
    ErrorMapper[DisassociateApprovalRuleTemplateFromRepositoryErrorBody]
] = _DisassociateApprovalRuleTemplateFromRepositoryError()
