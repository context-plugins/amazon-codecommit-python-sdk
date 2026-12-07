from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

BatchDescribeMergeConflictsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _BatchDescribeMergeConflictsError:
    def map(self, status_code: int, content: bytes) -> BatchDescribeMergeConflictsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


batch_describe_merge_conflicts_error_mapper: Final[
    ErrorMapper[BatchDescribeMergeConflictsErrorBody]
] = _BatchDescribeMergeConflictsError()
