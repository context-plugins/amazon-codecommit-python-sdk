from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetBlobDifferencesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetBlobDifferencesError:
    def map(self, status_code: int, content: bytes) -> GetBlobDifferencesErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_blob_differences_error_mapper: Final[ErrorMapper[GetBlobDifferencesErrorBody]] = _GetBlobDifferencesError()
