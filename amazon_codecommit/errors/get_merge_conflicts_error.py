from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetMergeConflictsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetMergeConflictsError:
    def map(self, status_code: int, content: bytes) -> GetMergeConflictsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_merge_conflicts_error_mapper: Final[ErrorMapper[GetMergeConflictsErrorBody]] = _GetMergeConflictsError()
