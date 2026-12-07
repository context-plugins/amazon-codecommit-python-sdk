from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCommentsForComparedCommitInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository where you want to compare commits."""

    before_commit_id: Optional[str] = Field(default=UNSET, alias="beforeCommitId")
    """To establish the directionality of the comparison, the full commit ID of the before commit."""

    after_commit_id: str = Field(alias="afterCommitId")
    """To establish the directionality of the comparison, the full commit ID of the after commit."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """An enumeration token that when provided in a request, returns the next batch of the results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """A non-zero, non-negative integer used to limit the number of returned results. The default is 100 comments, but
    you can configure up to 500."""


class GetCommentsForComparedCommitInputDict(TypedDict):
    repository_name: str
    before_commit_id: NotRequired[str]
    after_commit_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
