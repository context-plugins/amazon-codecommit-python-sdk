from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class EvaluatePullRequestApprovalRulesInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request you want to evaluate."""

    revision_id: str = Field(alias="revisionId")
    """The system-generated ID for the pull request revision. To retrieve the most recent revision ID for a pull
    request, use GetPullRequest."""


class EvaluatePullRequestApprovalRulesInputDict(TypedDict):
    pull_request_id: str
    revision_id: str
