from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribePullRequestEventsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribePullRequestEventsError:
    def map(self, status_code: int, content: bytes) -> DescribePullRequestEventsErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_pull_request_events_error_mapper: Final[
    ErrorMapper[DescribePullRequestEventsErrorBody]
] = _DescribePullRequestEventsError()
