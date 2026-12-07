from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdatePullRequestDescriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdatePullRequestDescriptionError:
    def map(self, status_code: int, content: bytes) -> UpdatePullRequestDescriptionErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_pull_request_description_error_mapper: Final[
    ErrorMapper[UpdatePullRequestDescriptionErrorBody]
] = _UpdatePullRequestDescriptionError()
