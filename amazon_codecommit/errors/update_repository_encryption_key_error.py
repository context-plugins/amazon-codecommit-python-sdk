from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateRepositoryEncryptionKeyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateRepositoryEncryptionKeyError:
    def map(self, status_code: int, content: bytes) -> UpdateRepositoryEncryptionKeyErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_repository_encryption_key_error_mapper: Final[
    ErrorMapper[UpdateRepositoryEncryptionKeyErrorBody]
] = _UpdateRepositoryEncryptionKeyError()
