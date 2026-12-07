from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdatePullRequestTitleErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdatePullRequestTitleError:
    def map(self, status_code: int, content: bytes) -> UpdatePullRequestTitleErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_pull_request_title_error_mapper: Final[
    ErrorMapper[UpdatePullRequestTitleErrorBody]
] = _UpdatePullRequestTitleError()
