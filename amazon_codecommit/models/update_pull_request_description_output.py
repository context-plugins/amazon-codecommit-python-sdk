from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .pull_request import PullRequest, PullRequestDict


class UpdatePullRequestDescriptionOutput(SdkBaseModel):
    pull_request: PullRequest = Field(alias="pullRequest")


class UpdatePullRequestDescriptionOutputDict(TypedDict):
    pull_request: PullRequestDict
