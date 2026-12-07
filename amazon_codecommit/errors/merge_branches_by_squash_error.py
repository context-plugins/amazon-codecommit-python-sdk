from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MergeBranchesBySquashErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MergeBranchesBySquashError:
    def map(self, status_code: int, content: bytes) -> MergeBranchesBySquashErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


merge_branches_by_squash_error_mapper: Final[
    ErrorMapper[MergeBranchesBySquashErrorBody]
] = _MergeBranchesBySquashError()
