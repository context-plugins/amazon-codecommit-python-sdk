from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .approval_rule_event_metadata import ApprovalRuleEventMetadata, ApprovalRuleEventMetadataDict
from .approval_rule_overridden_event_metadata import (
    ApprovalRuleOverriddenEventMetadata,
    ApprovalRuleOverriddenEventMetadataDict,
)
from .approval_state_changed_event_metadata import (
    ApprovalStateChangedEventMetadata,
    ApprovalStateChangedEventMetadataDict,
)
from .enums.pull_request_event_type_pull_request_event import PullRequestEventTypePullRequestEventOrStr
from .pull_request_created_event_metadata import PullRequestCreatedEventMetadata, PullRequestCreatedEventMetadataDict
from .pull_request_merged_state_changed_event_metadata import (
    PullRequestMergedStateChangedEventMetadata,
    PullRequestMergedStateChangedEventMetadataDict,
)
from .pull_request_source_reference_updated_event_metadata import (
    PullRequestSourceReferenceUpdatedEventMetadata,
    PullRequestSourceReferenceUpdatedEventMetadataDict,
)
from .pull_request_status_changed_event_metadata import (
    PullRequestStatusChangedEventMetadata,
    PullRequestStatusChangedEventMetadataDict,
)


class PullRequestEvent(SdkBaseModel):
    pull_request_id: Optional[str] = Field(default=UNSET, alias="pullRequestId")
    """The system-generated ID of the pull request."""

    event_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="eventDate")
    """The day and time of the pull request event, in timestamp format."""

    pull_request_event_type: Optional[PullRequestEventTypePullRequestEventOrStr] = Field(
        default=UNSET, alias="pullRequestEventType"
    )
    """The type of the pull request event (for example, a status change event (PULL_REQUEST_STATUS_CHANGED) or update
    event (PULL_REQUEST_SOURCE_REFERENCE_UPDATED))."""

    actor_arn: Optional[str] = Field(default=UNSET, alias="actorArn")
    """The Amazon Resource Name (ARN) of the user whose actions resulted in the event. Examples include updating the
    pull request with more commits or changing the status of a pull request."""

    pull_request_created_event_metadata: Optional[PullRequestCreatedEventMetadata] = Field(
        default=UNSET, alias="pullRequestCreatedEventMetadata"
    )
    pull_request_status_changed_event_metadata: Optional[PullRequestStatusChangedEventMetadata] = Field(
        default=UNSET, alias="pullRequestStatusChangedEventMetadata"
    )
    pull_request_source_reference_updated_event_metadata: Optional[
        PullRequestSourceReferenceUpdatedEventMetadata
    ] = Field(default=UNSET, alias="pullRequestSourceReferenceUpdatedEventMetadata")
    pull_request_merged_state_changed_event_metadata: Optional[PullRequestMergedStateChangedEventMetadata] = Field(
        default=UNSET, alias="pullRequestMergedStateChangedEventMetadata"
    )
    approval_rule_event_metadata: Optional[ApprovalRuleEventMetadata] = Field(
        default=UNSET, alias="approvalRuleEventMetadata"
    )
    approval_state_changed_event_metadata: Optional[ApprovalStateChangedEventMetadata] = Field(
        default=UNSET, alias="approvalStateChangedEventMetadata"
    )
    approval_rule_overridden_event_metadata: Optional[ApprovalRuleOverriddenEventMetadata] = Field(
        default=UNSET, alias="approvalRuleOverriddenEventMetadata"
    )


class PullRequestEventDict(TypedDict):
    pull_request_id: NotRequired[str]
    event_date: NotRequired[RFC3339DateTime]
    pull_request_event_type: NotRequired[PullRequestEventTypePullRequestEventOrStr]
    actor_arn: NotRequired[str]
    pull_request_created_event_metadata: NotRequired[PullRequestCreatedEventMetadataDict]
    pull_request_status_changed_event_metadata: NotRequired[PullRequestStatusChangedEventMetadataDict]
    pull_request_source_reference_updated_event_metadata: NotRequired[
        PullRequestSourceReferenceUpdatedEventMetadataDict
    ]
    pull_request_merged_state_changed_event_metadata: NotRequired[PullRequestMergedStateChangedEventMetadataDict]
    approval_rule_event_metadata: NotRequired[ApprovalRuleEventMetadataDict]
    approval_state_changed_event_metadata: NotRequired[ApprovalStateChangedEventMetadataDict]
    approval_rule_overridden_event_metadata: NotRequired[ApprovalRuleOverriddenEventMetadataDict]
