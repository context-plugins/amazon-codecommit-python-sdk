from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateApprovalRuleTemplateDescriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateApprovalRuleTemplateDescriptionError:
    def map(self, status_code: int, content: bytes) -> UpdateApprovalRuleTemplateDescriptionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_approval_rule_template_description_error_mapper: Final[
    ErrorMapper[UpdateApprovalRuleTemplateDescriptionErrorBody]
] = _UpdateApprovalRuleTemplateDescriptionError()
