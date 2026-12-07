from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class DiffChange(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The type of change for this line. Possible values: CONTEXT – Unchanged line included for surrounding context. ADD
    – Line added in the after blob. DELETE – Line removed from the before blob."""

    before_line_number: Optional[int] = Field(default=UNSET, alias="beforeLineNumber")
    """The 1-based line number in the before blob. This field is omitted for ADD lines."""

    after_line_number: Optional[int] = Field(default=UNSET, alias="afterLineNumber")
    """The 1-based line number in the after blob. This field is omitted for DELETE lines."""

    content: Optional[str] = UNSET
    """The text content of the line, without the trailing newline."""


class DiffChangeDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    before_line_number: NotRequired[int]
    after_line_number: NotRequired[int]
    content: NotRequired[str]
