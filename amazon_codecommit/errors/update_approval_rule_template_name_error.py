from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateApprovalRuleTemplateNameErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateApprovalRuleTemplateNameError:
    def map(self, status_code: int, content: bytes) -> UpdateApprovalRuleTemplateNameErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_approval_rule_template_name_error_mapper: Final[
    ErrorMapper[UpdateApprovalRuleTemplateNameErrorBody]
] = _UpdateApprovalRuleTemplateNameError()
