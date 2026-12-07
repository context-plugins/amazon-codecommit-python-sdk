from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .pull_request import PullRequest, PullRequestDict


class MergePullRequestByThreeWayOutput(SdkBaseModel):
    pull_request: Optional[PullRequest] = Field(default=UNSET, alias="pullRequest")


class MergePullRequestByThreeWayOutputDict(TypedDict):
    pull_request: NotRequired[PullRequestDict]
