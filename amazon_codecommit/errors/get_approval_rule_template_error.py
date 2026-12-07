from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetApprovalRuleTemplateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetApprovalRuleTemplateError:
    def map(self, status_code: int, content: bytes) -> GetApprovalRuleTemplateErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_approval_rule_template_error_mapper: Final[
    ErrorMapper[GetApprovalRuleTemplateErrorBody]
] = _GetApprovalRuleTemplateError()
