from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListAssociatedApprovalRuleTemplatesForRepositoryErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListAssociatedApprovalRuleTemplatesForRepositoryError:
    def map(self, status_code: int, content: bytes) -> ListAssociatedApprovalRuleTemplatesForRepositoryErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_associated_approval_rule_templates_for_repository_error_mapper: Final[
    ErrorMapper[ListAssociatedApprovalRuleTemplatesForRepositoryErrorBody]
] = _ListAssociatedApprovalRuleTemplatesForRepositoryError()
