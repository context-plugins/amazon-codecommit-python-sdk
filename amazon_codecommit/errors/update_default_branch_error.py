from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateDefaultBranchErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateDefaultBranchError:
    def map(self, status_code: int, content: bytes) -> UpdateDefaultBranchErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_default_branch_error_mapper: Final[ErrorMapper[UpdateDefaultBranchErrorBody]] = _UpdateDefaultBranchError()
