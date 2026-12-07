from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .difference import Difference, DifferenceDict


class GetDifferencesOutput(SdkBaseModel):
    differences: Optional[list[Difference]] = UNSET
    """A data type object that contains information about the differences, including whether the difference is added,
    modified, or deleted (A, D, M)."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """An enumeration token that can be used in a request to return the next batch of the results."""


class GetDifferencesOutputDict(TypedDict):
    differences: NotRequired[list[DifferenceDict]]
    next_token: NotRequired[str]
