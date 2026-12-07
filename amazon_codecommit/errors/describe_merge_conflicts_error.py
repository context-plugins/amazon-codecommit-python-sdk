from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeMergeConflictsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeMergeConflictsError:
    def map(self, status_code: int, content: bytes) -> DescribeMergeConflictsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_merge_conflicts_error_mapper: Final[
    ErrorMapper[DescribeMergeConflictsErrorBody]
] = _DescribeMergeConflictsError()
