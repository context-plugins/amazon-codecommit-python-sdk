from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListBranchesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListBranchesError:
    def map(self, status_code: int, content: bytes) -> ListBranchesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_branches_error_mapper: Final[ErrorMapper[ListBranchesErrorBody]] = _ListBranchesError()
