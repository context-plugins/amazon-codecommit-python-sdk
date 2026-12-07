from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListTagsForResourceOutput(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET
    """A list of tag key and value pairs associated with the specified resource."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that allows the operation to batch the next results of the operation."""


class ListTagsForResourceOutputDict(TypedDict):
    tags: NotRequired[dict[str, str]]
    next_token: NotRequired[str]
