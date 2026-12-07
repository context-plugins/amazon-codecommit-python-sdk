from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.override_status_override_pull_request_approval_rules_input import (
    OverrideStatusOverridePullRequestApprovalRulesInputOrStr,
)


class OverridePullRequestApprovalRulesInput(SdkBaseModel):
    pull_request_id: str = Field(alias="pullRequestId")
    """The system-generated ID of the pull request for which you want to override all approval rule requirements. To get
    this information, use GetPullRequest."""

    revision_id: str = Field(alias="revisionId")
    """The system-generated ID of the most recent revision of the pull request. You cannot override approval rules for
    anything but the most recent revision of a pull request. To get the revision ID, use GetPullRequest."""

    override_status: OverrideStatusOverridePullRequestApprovalRulesInputOrStr = Field(alias="overrideStatus")
    """Whether you want to set aside approval rule requirements for the pull request (OVERRIDE) or revoke a previous
    override and apply approval rule requirements (REVOKE). REVOKE status is not stored."""


class OverridePullRequestApprovalRulesInputDict(TypedDict):
    pull_request_id: str
    revision_id: str
    override_status: OverrideStatusOverridePullRequestApprovalRulesInputOrStr
