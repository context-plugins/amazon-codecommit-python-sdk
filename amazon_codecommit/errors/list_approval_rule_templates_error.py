from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListApprovalRuleTemplatesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListApprovalRuleTemplatesError:
    def map(self, status_code: int, content: bytes) -> ListApprovalRuleTemplatesErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_approval_rule_templates_error_mapper: Final[
    ErrorMapper[ListApprovalRuleTemplatesErrorBody]
] = _ListApprovalRuleTemplatesError()
