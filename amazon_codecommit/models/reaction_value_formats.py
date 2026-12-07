from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReactionValueFormats(SdkBaseModel):
    emoji: Optional[str] = UNSET
    """The Emoji Version 1.0 graphic of the reaction. These graphics are interpreted slightly differently on different
    operating systems."""

    short_code: Optional[str] = Field(default=UNSET, alias="shortCode")
    """The emoji short code for the reaction. Short codes are interpreted slightly differently on different operating
    systems."""

    unicode: Optional[str] = UNSET
    """The Unicode codepoint for the reaction."""


class ReactionValueFormatsDict(TypedDict):
    emoji: NotRequired[str]
    short_code: NotRequired[str]
    unicode: NotRequired[str]
