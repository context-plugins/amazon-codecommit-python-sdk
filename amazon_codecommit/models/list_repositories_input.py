from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.order import OrderOrStr
from .enums.sort_by import SortByOrStr


class ListRepositoriesInput(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that allows the operation to batch the results of the operation. Batch sizes are 1,000 for
    list repository operations. When the client sends the token back to CodeCommit, another page of 1,000 records is
    retrieved."""

    sort_by: Optional[SortByOrStr] = Field(default=UNSET, alias="sortBy")
    """The criteria used to sort the results of a list repositories operation."""

    order: Optional[OrderOrStr] = UNSET
    """The order in which to sort the results of a list repositories operation."""


class ListRepositoriesInputDict(TypedDict):
    next_token: NotRequired[str]
    sort_by: NotRequired[SortByOrStr]
    order: NotRequired[OrderOrStr]
