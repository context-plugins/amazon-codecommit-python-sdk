from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateUnreferencedMergeCommitErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateUnreferencedMergeCommitError:
    def map(self, status_code: int, content: bytes) -> CreateUnreferencedMergeCommitErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_unreferenced_merge_commit_error_mapper: Final[
    ErrorMapper[CreateUnreferencedMergeCommitErrorBody]
] = _CreateUnreferencedMergeCommitError()
