from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteApprovalRuleTemplateErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteApprovalRuleTemplateError:
    def map(self, status_code: int, content: bytes) -> DeleteApprovalRuleTemplateErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_approval_rule_template_error_mapper: Final[
    ErrorMapper[DeleteApprovalRuleTemplateErrorBody]
] = _DeleteApprovalRuleTemplateError()
