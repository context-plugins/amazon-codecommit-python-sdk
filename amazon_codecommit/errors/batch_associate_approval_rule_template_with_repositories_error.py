from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchAssociateApprovalRuleTemplateWithRepositoriesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchAssociateApprovalRuleTemplateWithRepositoriesError:
    def map(self, status_code: int, content: bytes) -> BatchAssociateApprovalRuleTemplateWithRepositoriesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_associate_approval_rule_template_with_repositories_error_mapper: Final[
    ErrorMapper[BatchAssociateApprovalRuleTemplateWithRepositoriesErrorBody]
] = _BatchAssociateApprovalRuleTemplateWithRepositoriesError()
