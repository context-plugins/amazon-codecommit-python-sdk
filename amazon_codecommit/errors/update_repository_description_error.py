from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateRepositoryDescriptionErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateRepositoryDescriptionError:
    def map(self, status_code: int, content: bytes) -> UpdateRepositoryDescriptionErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_repository_description_error_mapper: Final[
    ErrorMapper[UpdateRepositoryDescriptionErrorBody]
] = _UpdateRepositoryDescriptionError()
