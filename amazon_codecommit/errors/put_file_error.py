from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PutFileErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PutFileError:
    def map(self, status_code: int, content: bytes) -> PutFileErrorBody:
        match status_code:
            case 400 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_file_error_mapper: Final[ErrorMapper[PutFileErrorBody]] = _PutFileError()
