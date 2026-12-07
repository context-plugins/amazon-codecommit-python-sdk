from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetBlobErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetBlobError:
    def map(self, status_code: int, content: bytes) -> GetBlobErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_blob_error_mapper: Final[ErrorMapper[GetBlobErrorBody]] = _GetBlobError()
