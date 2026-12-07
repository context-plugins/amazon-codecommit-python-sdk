from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListApprovalRuleTemplatesInput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that, when provided in a request, returns the next batch of the results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """A non-zero, non-negative integer used to limit the number of returned results."""


class ListApprovalRuleTemplatesInputDict(TypedDict):
    next_token: NotRequired[str]
    max_results: NotRequired[int]
