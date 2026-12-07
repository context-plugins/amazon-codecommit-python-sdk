from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MergePullRequestByThreeWayErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MergePullRequestByThreeWayError:
    def map(self, status_code: int, content: bytes) -> MergePullRequestByThreeWayErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


merge_pull_request_by_three_way_error_mapper: Final[
    ErrorMapper[MergePullRequestByThreeWayErrorBody]
] = _MergePullRequestByThreeWayError()
