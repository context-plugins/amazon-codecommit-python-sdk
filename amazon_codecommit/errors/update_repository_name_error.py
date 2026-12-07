from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateRepositoryNameErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateRepositoryNameError:
    def map(self, status_code: int, content: bytes) -> UpdateRepositoryNameErrorBody:
        match status_code:
            case 400:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_repository_name_error_mapper: Final[ErrorMapper[UpdateRepositoryNameErrorBody]] = _UpdateRepositoryNameError()
