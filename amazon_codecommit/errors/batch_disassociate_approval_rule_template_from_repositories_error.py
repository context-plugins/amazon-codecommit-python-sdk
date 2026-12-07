from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchDisassociateApprovalRuleTemplateFromRepositoriesError:
    def map(self, status_code: int, content: bytes) -> BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_disassociate_approval_rule_template_from_repositories_error_mapper: Final[
    ErrorMapper[BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorBody]
] = _BatchDisassociateApprovalRuleTemplateFromRepositoriesError()
