from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateApprovalRuleTemplateContentErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateApprovalRuleTemplateContentError:
    def map(self, status_code: int, content: bytes) -> UpdateApprovalRuleTemplateContentErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_approval_rule_template_content_error_mapper: Final[
    ErrorMapper[UpdateApprovalRuleTemplateContentErrorBody]
] = _UpdateApprovalRuleTemplateContentError()
