from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .approval_rule import ApprovalRule, ApprovalRuleDict
from .enums.pull_request_status_pull_request import PullRequestStatusPullRequestOrStr
from .pull_request_target import PullRequestTarget, PullRequestTargetDict


class PullRequest(SdkBaseModel):
    pull_request_id: Optional[str] = Field(default=UNSET, alias="pullRequestId")
    """The system-generated ID of the pull request."""

    title: Optional[str] = UNSET
    """The user-defined title of the pull request. This title is displayed in the list of pull requests to other
    repository users."""

    description: Optional[str] = UNSET
    """The user-defined description of the pull request. This description can be used to clarify what should be reviewed
    and other details of the request."""

    last_activity_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastActivityDate")
    """The day and time of the last user or system activity on the pull request, in timestamp format."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date and time the pull request was originally created, in timestamp format."""

    pull_request_status: Optional[PullRequestStatusPullRequestOrStr] = Field(default=UNSET, alias="pullRequestStatus")
    """The status of the pull request. Pull request status can only change from OPEN to CLOSED."""

    author_arn: Optional[str] = Field(default=UNSET, alias="authorArn")
    """The Amazon Resource Name (ARN) of the user who created the pull request."""

    pull_request_targets: Optional[list[PullRequestTarget]] = Field(default=UNSET, alias="pullRequestTargets")
    """The targets of the pull request, including the source branch and destination branch for the pull request."""

    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, client-generated idempotency token that, when provided in a request, ensures the request cannot be
    repeated with a changed parameter. If a request is received with the same parameters and a token is included, the
    request returns information about the initial request that used that token."""

    revision_id: Optional[str] = Field(default=UNSET, alias="revisionId")
    """The system-generated revision ID for the pull request."""

    approval_rules: Optional[list[ApprovalRule]] = Field(default=UNSET, alias="approvalRules")
    """The approval rules applied to the pull request."""


class PullRequestDict(TypedDict):
    pull_request_id: NotRequired[str]
    title: NotRequired[str]
    description: NotRequired[str]
    last_activity_date: NotRequired[RFC3339DateTime]
    creation_date: NotRequired[RFC3339DateTime]
    pull_request_status: NotRequired[PullRequestStatusPullRequestOrStr]
    author_arn: NotRequired[str]
    pull_request_targets: NotRequired[list[PullRequestTargetDict]]
    client_request_token: NotRequired[str]
    revision_id: NotRequired[str]
    approval_rules: NotRequired[list[ApprovalRuleDict]]
