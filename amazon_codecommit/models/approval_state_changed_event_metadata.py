from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.approval_status import ApprovalStatusOrStr


class ApprovalStateChangedEventMetadata(SdkBaseModel):
    revision_id: Optional[str] = Field(default=UNSET, alias="revisionId")
    """The revision ID of the pull request when the approval state changed."""

    approval_status: Optional[ApprovalStatusOrStr] = Field(default=UNSET, alias="approvalStatus")
    """The approval status for the pull request."""


class ApprovalStateChangedEventMetadataDict(TypedDict):
    revision_id: NotRequired[str]
    approval_status: NotRequired[ApprovalStatusOrStr]
