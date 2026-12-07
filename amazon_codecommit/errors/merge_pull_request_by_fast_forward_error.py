from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MergePullRequestByFastForwardErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MergePullRequestByFastForwardError:
    def map(self, status_code: int, content: bytes) -> MergePullRequestByFastForwardErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


merge_pull_request_by_fast_forward_error_mapper: Final[
    ErrorMapper[MergePullRequestByFastForwardErrorBody]
] = _MergePullRequestByFastForwardError()
