from .approval_state import ApprovalState, ApprovalStateOrStr
from .approval_state_update_pull_request_approval_state_input import (
    ApprovalStateUpdatePullRequestApprovalStateInput,
    ApprovalStateUpdatePullRequestApprovalStateInputOrStr,
)
from .approval_status import ApprovalStatus, ApprovalStatusOrStr
from .base import Base, BaseOrStr
from .base_object_types import BaseObjectTypes, BaseObjectTypesOrStr
from .change_type import ChangeType, ChangeTypeOrStr
from .conflict_detail_level import ConflictDetailLevel, ConflictDetailLevelOrStr
from .conflict_resolution_strategy import ConflictResolutionStrategy, ConflictResolutionStrategyOrStr
from .destination import Destination, DestinationOrStr
from .destination_merge_operations import DestinationMergeOperations, DestinationMergeOperationsOrStr
from .destination_object_types import DestinationObjectTypes, DestinationObjectTypesOrStr
from .error_code import ErrorCode, ErrorCodeOrStr
from .event import Event, EventOrStr
from .file_mode import FileMode, FileModeOrStr
from .file_mode_aws_code_commit_file_api import FileModeAwsCodeCommitFileApi, FileModeAwsCodeCommitFileApiOrStr
from .file_mode_aws_code_commit_operations_api import (
    FileModeAwsCodeCommitOperationsApi,
    FileModeAwsCodeCommitOperationsApiOrStr,
)
from .file_mode_file import FileModeFile, FileModeFileOrStr
from .file_mode_put_file_input import FileModePutFileInput, FileModePutFileInputOrStr
from .file_mode_set_file_mode_entry import FileModeSetFileModeEntry, FileModeSetFileModeEntryOrStr
from .file_mode_symbolic_link import FileModeSymbolicLink, FileModeSymbolicLinkOrStr
from .merge_option import MergeOption, MergeOptionOrStr
from .merge_option_get_merge_options_output import (
    MergeOptionGetMergeOptionsOutput,
    MergeOptionGetMergeOptionsOutputOrStr,
)
from .merge_option_merge_metadata import MergeOptionMergeMetadata, MergeOptionMergeMetadataOrStr
from .order import Order, OrderOrStr
from .override_status import OverrideStatus, OverrideStatusOrStr
from .override_status_override_pull_request_approval_rules_input import (
    OverrideStatusOverridePullRequestApprovalRulesInput,
    OverrideStatusOverridePullRequestApprovalRulesInputOrStr,
)
from .pull_request_event_type import PullRequestEventType, PullRequestEventTypeOrStr
from .pull_request_event_type_pull_request_event import (
    PullRequestEventTypePullRequestEvent,
    PullRequestEventTypePullRequestEventOrStr,
)
from .pull_request_status import PullRequestStatus, PullRequestStatusOrStr
from .pull_request_status_list_pull_requests_input import (
    PullRequestStatusListPullRequestsInput,
    PullRequestStatusListPullRequestsInputOrStr,
)
from .pull_request_status_pull_request import PullRequestStatusPullRequest, PullRequestStatusPullRequestOrStr
from .pull_request_status_update_pull_request_status_input import (
    PullRequestStatusUpdatePullRequestStatusInput,
    PullRequestStatusUpdatePullRequestStatusInputOrStr,
)
from .relative_file_version import RelativeFileVersion, RelativeFileVersionOrStr
from .replacement_type import ReplacementType, ReplacementTypeOrStr
from .sort_by import SortBy, SortByOrStr
from .source import Source, SourceOrStr
from .source_merge_operations import SourceMergeOperations, SourceMergeOperationsOrStr
from .source_object_types import SourceObjectTypes, SourceObjectTypesOrStr
from .type import Type, TypeOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_aws_code_commit_branch_api import (
    XAmzTargetAwsCodeCommitBranchApi,
    XAmzTargetAwsCodeCommitBranchApiOrStr,
)
from .x_amz_target_aws_code_commit_comment_api import (
    XAmzTargetAwsCodeCommitCommentApi,
    XAmzTargetAwsCodeCommitCommentApiOrStr,
)
from .x_amz_target_aws_code_commit_commit_api import (
    XAmzTargetAwsCodeCommitCommitApi,
    XAmzTargetAwsCodeCommitCommitApiOrStr,
)
from .x_amz_target_aws_code_commit_file_api import XAmzTargetAwsCodeCommitFileApi, XAmzTargetAwsCodeCommitFileApiOrStr
from .x_amz_target_aws_code_commit_merge_conflict_api import (
    XAmzTargetAwsCodeCommitMergeConflictApi,
    XAmzTargetAwsCodeCommitMergeConflictApiOrStr,
)
from .x_amz_target_aws_code_commit_operations_api import (
    XAmzTargetAwsCodeCommitOperationsApi,
    XAmzTargetAwsCodeCommitOperationsApiOrStr,
)
from .x_amz_target_aws_code_commit_pull_request_api import (
    XAmzTargetAwsCodeCommitPullRequestApi,
    XAmzTargetAwsCodeCommitPullRequestApiOrStr,
)
from .x_amz_target_aws_code_commit_repository_api import (
    XAmzTargetAwsCodeCommitRepositoryApi,
    XAmzTargetAwsCodeCommitRepositoryApiOrStr,
)
from .x_amz_target_aws_code_commit_repository_trigger_api import (
    XAmzTargetAwsCodeCommitRepositoryTriggerApi,
    XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr,
)
from .x_amz_target_batch_associate_approval_rule_template_with_repositories import (
    XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositories,
    XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr,
)
from .x_amz_target_batch_disassociate_approval_rule_template_from_repositories import (
    XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositories,
    XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr,
)
from .x_amz_target_create_approval_rule_template import (
    XAmzTargetCreateApprovalRuleTemplate,
    XAmzTargetCreateApprovalRuleTemplateOrStr,
)
from .x_amz_target_create_commit import XAmzTargetCreateCommit, XAmzTargetCreateCommitOrStr
from .x_amz_target_create_pull_request_approval_rule import (
    XAmzTargetCreatePullRequestApprovalRule,
    XAmzTargetCreatePullRequestApprovalRuleOrStr,
)
from .x_amz_target_create_repository import XAmzTargetCreateRepository, XAmzTargetCreateRepositoryOrStr
from .x_amz_target_create_unreferenced_merge_commit import (
    XAmzTargetCreateUnreferencedMergeCommit,
    XAmzTargetCreateUnreferencedMergeCommitOrStr,
)
from .x_amz_target_delete_approval_rule_template import (
    XAmzTargetDeleteApprovalRuleTemplate,
    XAmzTargetDeleteApprovalRuleTemplateOrStr,
)
from .x_amz_target_delete_branch import XAmzTargetDeleteBranch, XAmzTargetDeleteBranchOrStr
from .x_amz_target_delete_comment_content import XAmzTargetDeleteCommentContent, XAmzTargetDeleteCommentContentOrStr
from .x_amz_target_delete_pull_request_approval_rule import (
    XAmzTargetDeletePullRequestApprovalRule,
    XAmzTargetDeletePullRequestApprovalRuleOrStr,
)
from .x_amz_target_delete_repository import XAmzTargetDeleteRepository, XAmzTargetDeleteRepositoryOrStr
from .x_amz_target_describe_merge_conflicts import (
    XAmzTargetDescribeMergeConflicts,
    XAmzTargetDescribeMergeConflictsOrStr,
)
from .x_amz_target_describe_pull_request_events import (
    XAmzTargetDescribePullRequestEvents,
    XAmzTargetDescribePullRequestEventsOrStr,
)
from .x_amz_target_disassociate_approval_rule_template_from_repository import (
    XAmzTargetDisassociateApprovalRuleTemplateFromRepository,
    XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr,
)
from .x_amz_target_get_approval_rule_template import (
    XAmzTargetGetApprovalRuleTemplate,
    XAmzTargetGetApprovalRuleTemplateOrStr,
)
from .x_amz_target_get_blob import XAmzTargetGetBlob, XAmzTargetGetBlobOrStr
from .x_amz_target_get_blob_differences import XAmzTargetGetBlobDifferences, XAmzTargetGetBlobDifferencesOrStr
from .x_amz_target_get_branch import XAmzTargetGetBranch, XAmzTargetGetBranchOrStr
from .x_amz_target_get_comment_reactions import XAmzTargetGetCommentReactions, XAmzTargetGetCommentReactionsOrStr
from .x_amz_target_get_comments_for_compared_commit import (
    XAmzTargetGetCommentsForComparedCommit,
    XAmzTargetGetCommentsForComparedCommitOrStr,
)
from .x_amz_target_get_comments_for_pull_request import (
    XAmzTargetGetCommentsForPullRequest,
    XAmzTargetGetCommentsForPullRequestOrStr,
)
from .x_amz_target_get_commit import XAmzTargetGetCommit, XAmzTargetGetCommitOrStr
from .x_amz_target_get_differences import XAmzTargetGetDifferences, XAmzTargetGetDifferencesOrStr
from .x_amz_target_get_file import XAmzTargetGetFile, XAmzTargetGetFileOrStr
from .x_amz_target_get_folder import XAmzTargetGetFolder, XAmzTargetGetFolderOrStr
from .x_amz_target_get_merge_commit import XAmzTargetGetMergeCommit, XAmzTargetGetMergeCommitOrStr
from .x_amz_target_get_merge_conflicts import XAmzTargetGetMergeConflicts, XAmzTargetGetMergeConflictsOrStr
from .x_amz_target_get_merge_options import XAmzTargetGetMergeOptions, XAmzTargetGetMergeOptionsOrStr
from .x_amz_target_get_pull_request import XAmzTargetGetPullRequest, XAmzTargetGetPullRequestOrStr
from .x_amz_target_get_pull_request_approval_states import (
    XAmzTargetGetPullRequestApprovalStates,
    XAmzTargetGetPullRequestApprovalStatesOrStr,
)
from .x_amz_target_get_pull_request_override_state import (
    XAmzTargetGetPullRequestOverrideState,
    XAmzTargetGetPullRequestOverrideStateOrStr,
)
from .x_amz_target_get_repository import XAmzTargetGetRepository, XAmzTargetGetRepositoryOrStr
from .x_amz_target_list_approval_rule_templates import (
    XAmzTargetListApprovalRuleTemplates,
    XAmzTargetListApprovalRuleTemplatesOrStr,
)
from .x_amz_target_list_associated_approval_rule_templates_for_repository import (
    XAmzTargetListAssociatedApprovalRuleTemplatesForRepository,
    XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr,
)
from .x_amz_target_list_branches import XAmzTargetListBranches, XAmzTargetListBranchesOrStr
from .x_amz_target_list_file_commit_history import XAmzTargetListFileCommitHistory, XAmzTargetListFileCommitHistoryOrStr
from .x_amz_target_list_pull_requests import XAmzTargetListPullRequests, XAmzTargetListPullRequestsOrStr
from .x_amz_target_list_repositories import XAmzTargetListRepositories, XAmzTargetListRepositoriesOrStr
from .x_amz_target_list_repositories_for_approval_rule_template import (
    XAmzTargetListRepositoriesForApprovalRuleTemplate,
    XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr,
)
from .x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResource, XAmzTargetListTagsForResourceOrStr
from .x_amz_target_merge_branches_by_fast_forward import (
    XAmzTargetMergeBranchesByFastForward,
    XAmzTargetMergeBranchesByFastForwardOrStr,
)
from .x_amz_target_merge_branches_by_squash import XAmzTargetMergeBranchesBySquash, XAmzTargetMergeBranchesBySquashOrStr
from .x_amz_target_merge_branches_by_three_way import (
    XAmzTargetMergeBranchesByThreeWay,
    XAmzTargetMergeBranchesByThreeWayOrStr,
)
from .x_amz_target_merge_pull_request_by_fast_forward import (
    XAmzTargetMergePullRequestByFastForward,
    XAmzTargetMergePullRequestByFastForwardOrStr,
)
from .x_amz_target_merge_pull_request_by_squash import (
    XAmzTargetMergePullRequestBySquash,
    XAmzTargetMergePullRequestBySquashOrStr,
)
from .x_amz_target_merge_pull_request_by_three_way import (
    XAmzTargetMergePullRequestByThreeWay,
    XAmzTargetMergePullRequestByThreeWayOrStr,
)
from .x_amz_target_override_pull_request_approval_rules import (
    XAmzTargetOverridePullRequestApprovalRules,
    XAmzTargetOverridePullRequestApprovalRulesOrStr,
)
from .x_amz_target_post_comment_for_compared_commit import (
    XAmzTargetPostCommentForComparedCommit,
    XAmzTargetPostCommentForComparedCommitOrStr,
)
from .x_amz_target_post_comment_for_pull_request import (
    XAmzTargetPostCommentForPullRequest,
    XAmzTargetPostCommentForPullRequestOrStr,
)
from .x_amz_target_post_comment_reply import XAmzTargetPostCommentReply, XAmzTargetPostCommentReplyOrStr
from .x_amz_target_put_comment_reaction import XAmzTargetPutCommentReaction, XAmzTargetPutCommentReactionOrStr
from .x_amz_target_put_file import XAmzTargetPutFile, XAmzTargetPutFileOrStr
from .x_amz_target_put_repository_triggers import XAmzTargetPutRepositoryTriggers, XAmzTargetPutRepositoryTriggersOrStr
from .x_amz_target_tag_resource import XAmzTargetTagResource, XAmzTargetTagResourceOrStr
from .x_amz_target_test_repository_triggers import (
    XAmzTargetTestRepositoryTriggers,
    XAmzTargetTestRepositoryTriggersOrStr,
)
from .x_amz_target_untag_resource import XAmzTargetUntagResource, XAmzTargetUntagResourceOrStr
from .x_amz_target_update_approval_rule_template_content import (
    XAmzTargetUpdateApprovalRuleTemplateContent,
    XAmzTargetUpdateApprovalRuleTemplateContentOrStr,
)
from .x_amz_target_update_approval_rule_template_description import (
    XAmzTargetUpdateApprovalRuleTemplateDescription,
    XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr,
)
from .x_amz_target_update_approval_rule_template_name import (
    XAmzTargetUpdateApprovalRuleTemplateName,
    XAmzTargetUpdateApprovalRuleTemplateNameOrStr,
)
from .x_amz_target_update_comment import XAmzTargetUpdateComment, XAmzTargetUpdateCommentOrStr
from .x_amz_target_update_default_branch import XAmzTargetUpdateDefaultBranch, XAmzTargetUpdateDefaultBranchOrStr
from .x_amz_target_update_pull_request_approval_rule_content import (
    XAmzTargetUpdatePullRequestApprovalRuleContent,
    XAmzTargetUpdatePullRequestApprovalRuleContentOrStr,
)
from .x_amz_target_update_pull_request_approval_state import (
    XAmzTargetUpdatePullRequestApprovalState,
    XAmzTargetUpdatePullRequestApprovalStateOrStr,
)
from .x_amz_target_update_pull_request_description import (
    XAmzTargetUpdatePullRequestDescription,
    XAmzTargetUpdatePullRequestDescriptionOrStr,
)
from .x_amz_target_update_pull_request_status import (
    XAmzTargetUpdatePullRequestStatus,
    XAmzTargetUpdatePullRequestStatusOrStr,
)
from .x_amz_target_update_pull_request_title import (
    XAmzTargetUpdatePullRequestTitle,
    XAmzTargetUpdatePullRequestTitleOrStr,
)
from .x_amz_target_update_repository_description import (
    XAmzTargetUpdateRepositoryDescription,
    XAmzTargetUpdateRepositoryDescriptionOrStr,
)
from .x_amz_target_update_repository_encryption_key import (
    XAmzTargetUpdateRepositoryEncryptionKey,
    XAmzTargetUpdateRepositoryEncryptionKeyOrStr,
)
from .x_amz_target_update_repository_name import XAmzTargetUpdateRepositoryName, XAmzTargetUpdateRepositoryNameOrStr

__all__ = [
    "ApprovalState",
    "ApprovalStateOrStr",
    "ApprovalStateUpdatePullRequestApprovalStateInput",
    "ApprovalStateUpdatePullRequestApprovalStateInputOrStr",
    "ApprovalStatus",
    "ApprovalStatusOrStr",
    "Base",
    "BaseObjectTypes",
    "BaseObjectTypesOrStr",
    "BaseOrStr",
    "ChangeType",
    "ChangeTypeOrStr",
    "ConflictDetailLevel",
    "ConflictDetailLevelOrStr",
    "ConflictResolutionStrategy",
    "ConflictResolutionStrategyOrStr",
    "Destination",
    "DestinationMergeOperations",
    "DestinationMergeOperationsOrStr",
    "DestinationObjectTypes",
    "DestinationObjectTypesOrStr",
    "DestinationOrStr",
    "ErrorCode",
    "ErrorCodeOrStr",
    "Event",
    "EventOrStr",
    "FileMode",
    "FileModeAwsCodeCommitFileApi",
    "FileModeAwsCodeCommitFileApiOrStr",
    "FileModeAwsCodeCommitOperationsApi",
    "FileModeAwsCodeCommitOperationsApiOrStr",
    "FileModeFile",
    "FileModeFileOrStr",
    "FileModeOrStr",
    "FileModePutFileInput",
    "FileModePutFileInputOrStr",
    "FileModeSetFileModeEntry",
    "FileModeSetFileModeEntryOrStr",
    "FileModeSymbolicLink",
    "FileModeSymbolicLinkOrStr",
    "MergeOption",
    "MergeOptionGetMergeOptionsOutput",
    "MergeOptionGetMergeOptionsOutputOrStr",
    "MergeOptionMergeMetadata",
    "MergeOptionMergeMetadataOrStr",
    "MergeOptionOrStr",
    "Order",
    "OrderOrStr",
    "OverrideStatus",
    "OverrideStatusOrStr",
    "OverrideStatusOverridePullRequestApprovalRulesInput",
    "OverrideStatusOverridePullRequestApprovalRulesInputOrStr",
    "PullRequestEventType",
    "PullRequestEventTypeOrStr",
    "PullRequestEventTypePullRequestEvent",
    "PullRequestEventTypePullRequestEventOrStr",
    "PullRequestStatus",
    "PullRequestStatusListPullRequestsInput",
    "PullRequestStatusListPullRequestsInputOrStr",
    "PullRequestStatusOrStr",
    "PullRequestStatusPullRequest",
    "PullRequestStatusPullRequestOrStr",
    "PullRequestStatusUpdatePullRequestStatusInput",
    "PullRequestStatusUpdatePullRequestStatusInputOrStr",
    "RelativeFileVersion",
    "RelativeFileVersionOrStr",
    "ReplacementType",
    "ReplacementTypeOrStr",
    "SortBy",
    "SortByOrStr",
    "Source",
    "SourceMergeOperations",
    "SourceMergeOperationsOrStr",
    "SourceObjectTypes",
    "SourceObjectTypesOrStr",
    "SourceOrStr",
    "Type",
    "TypeOrStr",
    "XAmzTarget",
    "XAmzTargetAwsCodeCommitBranchApi",
    "XAmzTargetAwsCodeCommitBranchApiOrStr",
    "XAmzTargetAwsCodeCommitCommentApi",
    "XAmzTargetAwsCodeCommitCommentApiOrStr",
    "XAmzTargetAwsCodeCommitCommitApi",
    "XAmzTargetAwsCodeCommitCommitApiOrStr",
    "XAmzTargetAwsCodeCommitFileApi",
    "XAmzTargetAwsCodeCommitFileApiOrStr",
    "XAmzTargetAwsCodeCommitMergeConflictApi",
    "XAmzTargetAwsCodeCommitMergeConflictApiOrStr",
    "XAmzTargetAwsCodeCommitOperationsApi",
    "XAmzTargetAwsCodeCommitOperationsApiOrStr",
    "XAmzTargetAwsCodeCommitPullRequestApi",
    "XAmzTargetAwsCodeCommitPullRequestApiOrStr",
    "XAmzTargetAwsCodeCommitRepositoryApi",
    "XAmzTargetAwsCodeCommitRepositoryApiOrStr",
    "XAmzTargetAwsCodeCommitRepositoryTriggerApi",
    "XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr",
    "XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositories",
    "XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr",
    "XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositories",
    "XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr",
    "XAmzTargetCreateApprovalRuleTemplate",
    "XAmzTargetCreateApprovalRuleTemplateOrStr",
    "XAmzTargetCreateCommit",
    "XAmzTargetCreateCommitOrStr",
    "XAmzTargetCreatePullRequestApprovalRule",
    "XAmzTargetCreatePullRequestApprovalRuleOrStr",
    "XAmzTargetCreateRepository",
    "XAmzTargetCreateRepositoryOrStr",
    "XAmzTargetCreateUnreferencedMergeCommit",
    "XAmzTargetCreateUnreferencedMergeCommitOrStr",
    "XAmzTargetDeleteApprovalRuleTemplate",
    "XAmzTargetDeleteApprovalRuleTemplateOrStr",
    "XAmzTargetDeleteBranch",
    "XAmzTargetDeleteBranchOrStr",
    "XAmzTargetDeleteCommentContent",
    "XAmzTargetDeleteCommentContentOrStr",
    "XAmzTargetDeletePullRequestApprovalRule",
    "XAmzTargetDeletePullRequestApprovalRuleOrStr",
    "XAmzTargetDeleteRepository",
    "XAmzTargetDeleteRepositoryOrStr",
    "XAmzTargetDescribeMergeConflicts",
    "XAmzTargetDescribeMergeConflictsOrStr",
    "XAmzTargetDescribePullRequestEvents",
    "XAmzTargetDescribePullRequestEventsOrStr",
    "XAmzTargetDisassociateApprovalRuleTemplateFromRepository",
    "XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr",
    "XAmzTargetGetApprovalRuleTemplate",
    "XAmzTargetGetApprovalRuleTemplateOrStr",
    "XAmzTargetGetBlob",
    "XAmzTargetGetBlobDifferences",
    "XAmzTargetGetBlobDifferencesOrStr",
    "XAmzTargetGetBlobOrStr",
    "XAmzTargetGetBranch",
    "XAmzTargetGetBranchOrStr",
    "XAmzTargetGetCommentReactions",
    "XAmzTargetGetCommentReactionsOrStr",
    "XAmzTargetGetCommentsForComparedCommit",
    "XAmzTargetGetCommentsForComparedCommitOrStr",
    "XAmzTargetGetCommentsForPullRequest",
    "XAmzTargetGetCommentsForPullRequestOrStr",
    "XAmzTargetGetCommit",
    "XAmzTargetGetCommitOrStr",
    "XAmzTargetGetDifferences",
    "XAmzTargetGetDifferencesOrStr",
    "XAmzTargetGetFile",
    "XAmzTargetGetFileOrStr",
    "XAmzTargetGetFolder",
    "XAmzTargetGetFolderOrStr",
    "XAmzTargetGetMergeCommit",
    "XAmzTargetGetMergeCommitOrStr",
    "XAmzTargetGetMergeConflicts",
    "XAmzTargetGetMergeConflictsOrStr",
    "XAmzTargetGetMergeOptions",
    "XAmzTargetGetMergeOptionsOrStr",
    "XAmzTargetGetPullRequest",
    "XAmzTargetGetPullRequestApprovalStates",
    "XAmzTargetGetPullRequestApprovalStatesOrStr",
    "XAmzTargetGetPullRequestOrStr",
    "XAmzTargetGetPullRequestOverrideState",
    "XAmzTargetGetPullRequestOverrideStateOrStr",
    "XAmzTargetGetRepository",
    "XAmzTargetGetRepositoryOrStr",
    "XAmzTargetListApprovalRuleTemplates",
    "XAmzTargetListApprovalRuleTemplatesOrStr",
    "XAmzTargetListAssociatedApprovalRuleTemplatesForRepository",
    "XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr",
    "XAmzTargetListBranches",
    "XAmzTargetListBranchesOrStr",
    "XAmzTargetListFileCommitHistory",
    "XAmzTargetListFileCommitHistoryOrStr",
    "XAmzTargetListPullRequests",
    "XAmzTargetListPullRequestsOrStr",
    "XAmzTargetListRepositories",
    "XAmzTargetListRepositoriesForApprovalRuleTemplate",
    "XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr",
    "XAmzTargetListRepositoriesOrStr",
    "XAmzTargetListTagsForResource",
    "XAmzTargetListTagsForResourceOrStr",
    "XAmzTargetMergeBranchesByFastForward",
    "XAmzTargetMergeBranchesByFastForwardOrStr",
    "XAmzTargetMergeBranchesBySquash",
    "XAmzTargetMergeBranchesBySquashOrStr",
    "XAmzTargetMergeBranchesByThreeWay",
    "XAmzTargetMergeBranchesByThreeWayOrStr",
    "XAmzTargetMergePullRequestByFastForward",
    "XAmzTargetMergePullRequestByFastForwardOrStr",
    "XAmzTargetMergePullRequestBySquash",
    "XAmzTargetMergePullRequestBySquashOrStr",
    "XAmzTargetMergePullRequestByThreeWay",
    "XAmzTargetMergePullRequestByThreeWayOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetOverridePullRequestApprovalRules",
    "XAmzTargetOverridePullRequestApprovalRulesOrStr",
    "XAmzTargetPostCommentForComparedCommit",
    "XAmzTargetPostCommentForComparedCommitOrStr",
    "XAmzTargetPostCommentForPullRequest",
    "XAmzTargetPostCommentForPullRequestOrStr",
    "XAmzTargetPostCommentReply",
    "XAmzTargetPostCommentReplyOrStr",
    "XAmzTargetPutCommentReaction",
    "XAmzTargetPutCommentReactionOrStr",
    "XAmzTargetPutFile",
    "XAmzTargetPutFileOrStr",
    "XAmzTargetPutRepositoryTriggers",
    "XAmzTargetPutRepositoryTriggersOrStr",
    "XAmzTargetTagResource",
    "XAmzTargetTagResourceOrStr",
    "XAmzTargetTestRepositoryTriggers",
    "XAmzTargetTestRepositoryTriggersOrStr",
    "XAmzTargetUntagResource",
    "XAmzTargetUntagResourceOrStr",
    "XAmzTargetUpdateApprovalRuleTemplateContent",
    "XAmzTargetUpdateApprovalRuleTemplateContentOrStr",
    "XAmzTargetUpdateApprovalRuleTemplateDescription",
    "XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr",
    "XAmzTargetUpdateApprovalRuleTemplateName",
    "XAmzTargetUpdateApprovalRuleTemplateNameOrStr",
    "XAmzTargetUpdateComment",
    "XAmzTargetUpdateCommentOrStr",
    "XAmzTargetUpdateDefaultBranch",
    "XAmzTargetUpdateDefaultBranchOrStr",
    "XAmzTargetUpdatePullRequestApprovalRuleContent",
    "XAmzTargetUpdatePullRequestApprovalRuleContentOrStr",
    "XAmzTargetUpdatePullRequestApprovalState",
    "XAmzTargetUpdatePullRequestApprovalStateOrStr",
    "XAmzTargetUpdatePullRequestDescription",
    "XAmzTargetUpdatePullRequestDescriptionOrStr",
    "XAmzTargetUpdatePullRequestStatus",
    "XAmzTargetUpdatePullRequestStatusOrStr",
    "XAmzTargetUpdatePullRequestTitle",
    "XAmzTargetUpdatePullRequestTitleOrStr",
    "XAmzTargetUpdateRepositoryDescription",
    "XAmzTargetUpdateRepositoryDescriptionOrStr",
    "XAmzTargetUpdateRepositoryEncryptionKey",
    "XAmzTargetUpdateRepositoryEncryptionKeyOrStr",
    "XAmzTargetUpdateRepositoryName",
    "XAmzTargetUpdateRepositoryNameOrStr",
]
