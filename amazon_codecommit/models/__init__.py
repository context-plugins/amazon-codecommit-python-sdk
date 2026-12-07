from . import enums
from .actor_does_not_exist_exception import ActorDoesNotExistException, ActorDoesNotExistExceptionDict
from .actor_does_not_exist_exception_error import ActorDoesNotExistExceptionError, ActorDoesNotExistExceptionErrorDict
from .approval import Approval, ApprovalDict
from .approval_rule import ApprovalRule, ApprovalRuleDict
from .approval_rule_content_required_exception import (
    ApprovalRuleContentRequiredException,
    ApprovalRuleContentRequiredExceptionDict,
)
from .approval_rule_content_required_exception_error import (
    ApprovalRuleContentRequiredExceptionError,
    ApprovalRuleContentRequiredExceptionErrorDict,
)
from .approval_rule_event_metadata import ApprovalRuleEventMetadata, ApprovalRuleEventMetadataDict
from .approval_rule_name_required_exception import (
    ApprovalRuleNameRequiredException,
    ApprovalRuleNameRequiredExceptionDict,
)
from .approval_rule_name_required_exception_error import (
    ApprovalRuleNameRequiredExceptionError,
    ApprovalRuleNameRequiredExceptionErrorDict,
)
from .approval_rule_overridden_event_metadata import (
    ApprovalRuleOverriddenEventMetadata,
    ApprovalRuleOverriddenEventMetadataDict,
)
from .approval_rule_template import ApprovalRuleTemplate, ApprovalRuleTemplateDict
from .approval_rule_template_content_required_exception import (
    ApprovalRuleTemplateContentRequiredException,
    ApprovalRuleTemplateContentRequiredExceptionDict,
)
from .approval_rule_template_content_required_exception_error import (
    ApprovalRuleTemplateContentRequiredExceptionError,
    ApprovalRuleTemplateContentRequiredExceptionErrorDict,
)
from .approval_rule_template_does_not_exist_exception import (
    ApprovalRuleTemplateDoesNotExistException,
    ApprovalRuleTemplateDoesNotExistExceptionDict,
)
from .approval_rule_template_does_not_exist_exception_error import (
    ApprovalRuleTemplateDoesNotExistExceptionError,
    ApprovalRuleTemplateDoesNotExistExceptionErrorDict,
)
from .approval_rule_template_in_use_exception import (
    ApprovalRuleTemplateInUseException,
    ApprovalRuleTemplateInUseExceptionDict,
)
from .approval_rule_template_in_use_exception_error import (
    ApprovalRuleTemplateInUseExceptionError,
    ApprovalRuleTemplateInUseExceptionErrorDict,
)
from .approval_state_changed_event_metadata import (
    ApprovalStateChangedEventMetadata,
    ApprovalStateChangedEventMetadataDict,
)
from .approval_state_required_exception import ApprovalStateRequiredException, ApprovalStateRequiredExceptionDict
from .approval_state_required_exception_error import (
    ApprovalStateRequiredExceptionError,
    ApprovalStateRequiredExceptionErrorDict,
)
from .associate_approval_rule_template_with_repository_input import (
    AssociateApprovalRuleTemplateWithRepositoryInput,
    AssociateApprovalRuleTemplateWithRepositoryInputDict,
)
from .author_does_not_exist_exception import AuthorDoesNotExistException, AuthorDoesNotExistExceptionDict
from .author_does_not_exist_exception_error import (
    AuthorDoesNotExistExceptionError,
    AuthorDoesNotExistExceptionErrorDict,
)
from .batch_associate_approval_rule_template_with_repositories_error import (
    BatchAssociateApprovalRuleTemplateWithRepositoriesError,
    BatchAssociateApprovalRuleTemplateWithRepositoriesErrorDict,
)
from .batch_associate_approval_rule_template_with_repositories_input import (
    BatchAssociateApprovalRuleTemplateWithRepositoriesInput,
    BatchAssociateApprovalRuleTemplateWithRepositoriesInputDict,
)
from .batch_associate_approval_rule_template_with_repositories_output import (
    BatchAssociateApprovalRuleTemplateWithRepositoriesOutput,
    BatchAssociateApprovalRuleTemplateWithRepositoriesOutputDict,
)
from .batch_describe_merge_conflicts_error import BatchDescribeMergeConflictsError, BatchDescribeMergeConflictsErrorDict
from .batch_describe_merge_conflicts_input import BatchDescribeMergeConflictsInput, BatchDescribeMergeConflictsInputDict
from .batch_describe_merge_conflicts_output import (
    BatchDescribeMergeConflictsOutput,
    BatchDescribeMergeConflictsOutputDict,
)
from .batch_disassociate_approval_rule_template_from_repositories_error import (
    BatchDisassociateApprovalRuleTemplateFromRepositoriesError,
    BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorDict,
)
from .batch_disassociate_approval_rule_template_from_repositories_input import (
    BatchDisassociateApprovalRuleTemplateFromRepositoriesInput,
    BatchDisassociateApprovalRuleTemplateFromRepositoriesInputDict,
)
from .batch_disassociate_approval_rule_template_from_repositories_output import (
    BatchDisassociateApprovalRuleTemplateFromRepositoriesOutput,
    BatchDisassociateApprovalRuleTemplateFromRepositoriesOutputDict,
)
from .batch_get_commits_error import BatchGetCommitsError, BatchGetCommitsErrorDict
from .batch_get_commits_input import BatchGetCommitsInput, BatchGetCommitsInputDict
from .batch_get_commits_output import BatchGetCommitsOutput, BatchGetCommitsOutputDict
from .batch_get_repositories_error import BatchGetRepositoriesError, BatchGetRepositoriesErrorDict
from .batch_get_repositories_input import BatchGetRepositoriesInput, BatchGetRepositoriesInputDict
from .batch_get_repositories_output import BatchGetRepositoriesOutput, BatchGetRepositoriesOutputDict
from .before_commit_id_and_after_commit_id_are_same_exception import (
    BeforeCommitIdAndAfterCommitIdAreSameException,
    BeforeCommitIdAndAfterCommitIdAreSameExceptionDict,
)
from .before_commit_id_and_after_commit_id_are_same_exception_error import (
    BeforeCommitIdAndAfterCommitIdAreSameExceptionError,
    BeforeCommitIdAndAfterCommitIdAreSameExceptionErrorDict,
)
from .blob_id_does_not_exist_exception import BlobIdDoesNotExistException, BlobIdDoesNotExistExceptionDict
from .blob_id_does_not_exist_exception_error import (
    BlobIdDoesNotExistExceptionError,
    BlobIdDoesNotExistExceptionErrorDict,
)
from .blob_metadata import BlobMetadata, BlobMetadataDict
from .branch_does_not_exist_exception import BranchDoesNotExistException, BranchDoesNotExistExceptionDict
from .branch_does_not_exist_exception_error import (
    BranchDoesNotExistExceptionError,
    BranchDoesNotExistExceptionErrorDict,
)
from .branch_info import BranchInfo, BranchInfoDict
from .branch_name_exists_exception import BranchNameExistsException, BranchNameExistsExceptionDict
from .branch_name_exists_exception_error import BranchNameExistsExceptionError, BranchNameExistsExceptionErrorDict
from .branch_name_required_exception import BranchNameRequiredException, BranchNameRequiredExceptionDict
from .branch_name_required_exception_error import BranchNameRequiredExceptionError, BranchNameRequiredExceptionErrorDict
from .client_request_token_required_exception import (
    ClientRequestTokenRequiredException,
    ClientRequestTokenRequiredExceptionDict,
)
from .client_request_token_required_exception_error import (
    ClientRequestTokenRequiredExceptionError,
    ClientRequestTokenRequiredExceptionErrorDict,
)
from .comment import Comment, CommentDict
from .comment_content_required_exception import CommentContentRequiredException, CommentContentRequiredExceptionDict
from .comment_content_required_exception_error import (
    CommentContentRequiredExceptionError,
    CommentContentRequiredExceptionErrorDict,
)
from .comment_deleted_exception import CommentDeletedException, CommentDeletedExceptionDict
from .comment_deleted_exception_error import CommentDeletedExceptionError, CommentDeletedExceptionErrorDict
from .comments_for_compared_commit import CommentsForComparedCommit, CommentsForComparedCommitDict
from .comments_for_pull_request import CommentsForPullRequest, CommentsForPullRequestDict
from .commit import Commit, CommitDict
from .commit_does_not_exist_exception import CommitDoesNotExistException, CommitDoesNotExistExceptionDict
from .commit_does_not_exist_exception_error import (
    CommitDoesNotExistExceptionError,
    CommitDoesNotExistExceptionErrorDict,
)
from .commit_id_does_not_exist_exception import CommitIdDoesNotExistException, CommitIdDoesNotExistExceptionDict
from .commit_id_does_not_exist_exception_error import (
    CommitIdDoesNotExistExceptionError,
    CommitIdDoesNotExistExceptionErrorDict,
)
from .commit_ids_limit_exceeded_exception import CommitIdsLimitExceededException, CommitIdsLimitExceededExceptionDict
from .commit_ids_limit_exceeded_exception_error import (
    CommitIdsLimitExceededExceptionError,
    CommitIdsLimitExceededExceptionErrorDict,
)
from .commit_message_length_exceeded_exception import (
    CommitMessageLengthExceededException,
    CommitMessageLengthExceededExceptionDict,
)
from .commit_message_length_exceeded_exception_error import (
    CommitMessageLengthExceededExceptionError,
    CommitMessageLengthExceededExceptionErrorDict,
)
from .concurrent_reference_update_exception import (
    ConcurrentReferenceUpdateException,
    ConcurrentReferenceUpdateExceptionDict,
)
from .concurrent_reference_update_exception_error import (
    ConcurrentReferenceUpdateExceptionError,
    ConcurrentReferenceUpdateExceptionErrorDict,
)
from .conflict import Conflict, ConflictDict
from .conflict_metadata import ConflictMetadata, ConflictMetadataDict
from .conflict_resolution import ConflictResolution, ConflictResolutionDict
from .create_approval_rule_template_input import CreateApprovalRuleTemplateInput, CreateApprovalRuleTemplateInputDict
from .create_approval_rule_template_output import CreateApprovalRuleTemplateOutput, CreateApprovalRuleTemplateOutputDict
from .create_branch_input import CreateBranchInput, CreateBranchInputDict
from .create_commit_input import CreateCommitInput, CreateCommitInputDict
from .create_commit_output import CreateCommitOutput, CreateCommitOutputDict
from .create_pull_request_approval_rule_input import (
    CreatePullRequestApprovalRuleInput,
    CreatePullRequestApprovalRuleInputDict,
)
from .create_pull_request_approval_rule_output import (
    CreatePullRequestApprovalRuleOutput,
    CreatePullRequestApprovalRuleOutputDict,
)
from .create_pull_request_input import CreatePullRequestInput, CreatePullRequestInputDict
from .create_pull_request_output import CreatePullRequestOutput, CreatePullRequestOutputDict
from .create_repository_input import CreateRepositoryInput, CreateRepositoryInputDict
from .create_repository_output import CreateRepositoryOutput, CreateRepositoryOutputDict
from .create_unreferenced_merge_commit_input import (
    CreateUnreferencedMergeCommitInput,
    CreateUnreferencedMergeCommitInputDict,
)
from .create_unreferenced_merge_commit_output import (
    CreateUnreferencedMergeCommitOutput,
    CreateUnreferencedMergeCommitOutputDict,
)
from .delete_approval_rule_template_input import DeleteApprovalRuleTemplateInput, DeleteApprovalRuleTemplateInputDict
from .delete_approval_rule_template_output import DeleteApprovalRuleTemplateOutput, DeleteApprovalRuleTemplateOutputDict
from .delete_branch_input import DeleteBranchInput, DeleteBranchInputDict
from .delete_branch_output import DeleteBranchOutput, DeleteBranchOutputDict
from .delete_comment_content_input import DeleteCommentContentInput, DeleteCommentContentInputDict
from .delete_comment_content_output import DeleteCommentContentOutput, DeleteCommentContentOutputDict
from .delete_file_entry import DeleteFileEntry, DeleteFileEntryDict
from .delete_file_input import DeleteFileInput, DeleteFileInputDict
from .delete_file_output import DeleteFileOutput, DeleteFileOutputDict
from .delete_pull_request_approval_rule_input import (
    DeletePullRequestApprovalRuleInput,
    DeletePullRequestApprovalRuleInputDict,
)
from .delete_pull_request_approval_rule_output import (
    DeletePullRequestApprovalRuleOutput,
    DeletePullRequestApprovalRuleOutputDict,
)
from .delete_repository_input import DeleteRepositoryInput, DeleteRepositoryInputDict
from .delete_repository_output import DeleteRepositoryOutput, DeleteRepositoryOutputDict
from .describe_merge_conflicts_input import DescribeMergeConflictsInput, DescribeMergeConflictsInputDict
from .describe_merge_conflicts_output import DescribeMergeConflictsOutput, DescribeMergeConflictsOutputDict
from .describe_pull_request_events_input import DescribePullRequestEventsInput, DescribePullRequestEventsInputDict
from .describe_pull_request_events_output import DescribePullRequestEventsOutput, DescribePullRequestEventsOutputDict
from .diff_change import DiffChange, DiffChangeDict
from .diff_hunk import DiffHunk, DiffHunkDict
from .difference import Difference, DifferenceDict
from .disassociate_approval_rule_template_from_repository_input import (
    DisassociateApprovalRuleTemplateFromRepositoryInput,
    DisassociateApprovalRuleTemplateFromRepositoryInputDict,
)
from .encryption_integrity_checks_failed_exception import (
    EncryptionIntegrityChecksFailedException,
    EncryptionIntegrityChecksFailedExceptionDict,
)
from .encryption_integrity_checks_failed_exception_error import (
    EncryptionIntegrityChecksFailedExceptionError,
    EncryptionIntegrityChecksFailedExceptionErrorDict,
)
from .encryption_key_access_denied_exception import (
    EncryptionKeyAccessDeniedException,
    EncryptionKeyAccessDeniedExceptionDict,
)
from .encryption_key_access_denied_exception_error import (
    EncryptionKeyAccessDeniedExceptionError,
    EncryptionKeyAccessDeniedExceptionErrorDict,
)
from .evaluate_pull_request_approval_rules_input import (
    EvaluatePullRequestApprovalRulesInput,
    EvaluatePullRequestApprovalRulesInputDict,
)
from .evaluate_pull_request_approval_rules_output import (
    EvaluatePullRequestApprovalRulesOutput,
    EvaluatePullRequestApprovalRulesOutputDict,
)
from .evaluation import Evaluation, EvaluationDict
from .file import File, FileDict
from .file_metadata import FileMetadata, FileMetadataDict
from .file_modes import FileModes, FileModesDict
from .file_sizes import FileSizes, FileSizesDict
from .file_version import FileVersion, FileVersionDict
from .folder import Folder, FolderDict
from .get_approval_rule_template_input import GetApprovalRuleTemplateInput, GetApprovalRuleTemplateInputDict
from .get_approval_rule_template_output import GetApprovalRuleTemplateOutput, GetApprovalRuleTemplateOutputDict
from .get_blob_differences_input import GetBlobDifferencesInput, GetBlobDifferencesInputDict
from .get_blob_differences_output import GetBlobDifferencesOutput, GetBlobDifferencesOutputDict
from .get_blob_input import GetBlobInput, GetBlobInputDict
from .get_blob_output import GetBlobOutput, GetBlobOutputDict
from .get_branch_input import GetBranchInput, GetBranchInputDict
from .get_branch_output import GetBranchOutput, GetBranchOutputDict
from .get_comment_input import GetCommentInput, GetCommentInputDict
from .get_comment_output import GetCommentOutput, GetCommentOutputDict
from .get_comment_reactions_input import GetCommentReactionsInput, GetCommentReactionsInputDict
from .get_comment_reactions_output import GetCommentReactionsOutput, GetCommentReactionsOutputDict
from .get_comments_for_compared_commit_input import (
    GetCommentsForComparedCommitInput,
    GetCommentsForComparedCommitInputDict,
)
from .get_comments_for_compared_commit_output import (
    GetCommentsForComparedCommitOutput,
    GetCommentsForComparedCommitOutputDict,
)
from .get_comments_for_pull_request_input import GetCommentsForPullRequestInput, GetCommentsForPullRequestInputDict
from .get_comments_for_pull_request_output import GetCommentsForPullRequestOutput, GetCommentsForPullRequestOutputDict
from .get_commit_input import GetCommitInput, GetCommitInputDict
from .get_commit_output import GetCommitOutput, GetCommitOutputDict
from .get_differences_input import GetDifferencesInput, GetDifferencesInputDict
from .get_differences_output import GetDifferencesOutput, GetDifferencesOutputDict
from .get_file_input import GetFileInput, GetFileInputDict
from .get_file_output import GetFileOutput, GetFileOutputDict
from .get_folder_input import GetFolderInput, GetFolderInputDict
from .get_folder_output import GetFolderOutput, GetFolderOutputDict
from .get_merge_commit_input import GetMergeCommitInput, GetMergeCommitInputDict
from .get_merge_commit_output import GetMergeCommitOutput, GetMergeCommitOutputDict
from .get_merge_conflicts_input import GetMergeConflictsInput, GetMergeConflictsInputDict
from .get_merge_conflicts_output import GetMergeConflictsOutput, GetMergeConflictsOutputDict
from .get_merge_options_input import GetMergeOptionsInput, GetMergeOptionsInputDict
from .get_merge_options_output import GetMergeOptionsOutput, GetMergeOptionsOutputDict
from .get_pull_request_approval_states_input import (
    GetPullRequestApprovalStatesInput,
    GetPullRequestApprovalStatesInputDict,
)
from .get_pull_request_approval_states_output import (
    GetPullRequestApprovalStatesOutput,
    GetPullRequestApprovalStatesOutputDict,
)
from .get_pull_request_input import GetPullRequestInput, GetPullRequestInputDict
from .get_pull_request_output import GetPullRequestOutput, GetPullRequestOutputDict
from .get_pull_request_override_state_input import (
    GetPullRequestOverrideStateInput,
    GetPullRequestOverrideStateInputDict,
)
from .get_pull_request_override_state_output import (
    GetPullRequestOverrideStateOutput,
    GetPullRequestOverrideStateOutputDict,
)
from .get_repository_input import GetRepositoryInput, GetRepositoryInputDict
from .get_repository_output import GetRepositoryOutput, GetRepositoryOutputDict
from .get_repository_triggers_input import GetRepositoryTriggersInput, GetRepositoryTriggersInputDict
from .get_repository_triggers_output import GetRepositoryTriggersOutput, GetRepositoryTriggersOutputDict
from .invalid_continuation_token_exception import (
    InvalidContinuationTokenException,
    InvalidContinuationTokenExceptionDict,
)
from .invalid_continuation_token_exception_error import (
    InvalidContinuationTokenExceptionError,
    InvalidContinuationTokenExceptionErrorDict,
)
from .invalid_description_exception import InvalidDescriptionException, InvalidDescriptionExceptionDict
from .invalid_description_exception_error import InvalidDescriptionExceptionError, InvalidDescriptionExceptionErrorDict
from .invalid_pull_request_id_exception import InvalidPullRequestIdException, InvalidPullRequestIdExceptionDict
from .invalid_pull_request_id_exception_error import (
    InvalidPullRequestIdExceptionError,
    InvalidPullRequestIdExceptionErrorDict,
)
from .invalid_repository_name_exception import InvalidRepositoryNameException, InvalidRepositoryNameExceptionDict
from .invalid_repository_name_exception_error import (
    InvalidRepositoryNameExceptionError,
    InvalidRepositoryNameExceptionErrorDict,
)
from .is_binary_file import IsBinaryFile, IsBinaryFileDict
from .list_approval_rule_templates_input import ListApprovalRuleTemplatesInput, ListApprovalRuleTemplatesInputDict
from .list_approval_rule_templates_output import ListApprovalRuleTemplatesOutput, ListApprovalRuleTemplatesOutputDict
from .list_associated_approval_rule_templates_for_repository_input import (
    ListAssociatedApprovalRuleTemplatesForRepositoryInput,
    ListAssociatedApprovalRuleTemplatesForRepositoryInputDict,
)
from .list_associated_approval_rule_templates_for_repository_output import (
    ListAssociatedApprovalRuleTemplatesForRepositoryOutput,
    ListAssociatedApprovalRuleTemplatesForRepositoryOutputDict,
)
from .list_branches_input import ListBranchesInput, ListBranchesInputDict
from .list_branches_output import ListBranchesOutput, ListBranchesOutputDict
from .list_file_commit_history_request import ListFileCommitHistoryRequest, ListFileCommitHistoryRequestDict
from .list_file_commit_history_response import ListFileCommitHistoryResponse, ListFileCommitHistoryResponseDict
from .list_pull_requests_input import ListPullRequestsInput, ListPullRequestsInputDict
from .list_pull_requests_output import ListPullRequestsOutput, ListPullRequestsOutputDict
from .list_repositories_for_approval_rule_template_input import (
    ListRepositoriesForApprovalRuleTemplateInput,
    ListRepositoriesForApprovalRuleTemplateInputDict,
)
from .list_repositories_for_approval_rule_template_output import (
    ListRepositoriesForApprovalRuleTemplateOutput,
    ListRepositoriesForApprovalRuleTemplateOutputDict,
)
from .list_repositories_input import ListRepositoriesInput, ListRepositoriesInputDict
from .list_repositories_output import ListRepositoriesOutput, ListRepositoriesOutputDict
from .list_tags_for_resource_input import ListTagsForResourceInput, ListTagsForResourceInputDict
from .list_tags_for_resource_output import ListTagsForResourceOutput, ListTagsForResourceOutputDict
from .location import Location, LocationDict
from .merge_branches_by_fast_forward_input import MergeBranchesByFastForwardInput, MergeBranchesByFastForwardInputDict
from .merge_branches_by_fast_forward_output import (
    MergeBranchesByFastForwardOutput,
    MergeBranchesByFastForwardOutputDict,
)
from .merge_branches_by_squash_input import MergeBranchesBySquashInput, MergeBranchesBySquashInputDict
from .merge_branches_by_squash_output import MergeBranchesBySquashOutput, MergeBranchesBySquashOutputDict
from .merge_branches_by_three_way_input import MergeBranchesByThreeWayInput, MergeBranchesByThreeWayInputDict
from .merge_branches_by_three_way_output import MergeBranchesByThreeWayOutput, MergeBranchesByThreeWayOutputDict
from .merge_hunk import MergeHunk, MergeHunkDict
from .merge_hunk_detail import MergeHunkDetail, MergeHunkDetailDict
from .merge_metadata import MergeMetadata, MergeMetadataDict
from .merge_operations import MergeOperations, MergeOperationsDict
from .merge_pull_request_by_fast_forward_input import (
    MergePullRequestByFastForwardInput,
    MergePullRequestByFastForwardInputDict,
)
from .merge_pull_request_by_fast_forward_output import (
    MergePullRequestByFastForwardOutput,
    MergePullRequestByFastForwardOutputDict,
)
from .merge_pull_request_by_squash_input import MergePullRequestBySquashInput, MergePullRequestBySquashInputDict
from .merge_pull_request_by_squash_output import MergePullRequestBySquashOutput, MergePullRequestBySquashOutputDict
from .merge_pull_request_by_three_way_input import MergePullRequestByThreeWayInput, MergePullRequestByThreeWayInputDict
from .merge_pull_request_by_three_way_output import (
    MergePullRequestByThreeWayOutput,
    MergePullRequestByThreeWayOutputDict,
)
from .object_types import ObjectTypes, ObjectTypesDict
from .origin_approval_rule_template import OriginApprovalRuleTemplate, OriginApprovalRuleTemplateDict
from .override_pull_request_approval_rules_input import (
    OverridePullRequestApprovalRulesInput,
    OverridePullRequestApprovalRulesInputDict,
)
from .post_comment_for_compared_commit_input import (
    PostCommentForComparedCommitInput,
    PostCommentForComparedCommitInputDict,
)
from .post_comment_for_compared_commit_output import (
    PostCommentForComparedCommitOutput,
    PostCommentForComparedCommitOutputDict,
)
from .post_comment_for_pull_request_input import PostCommentForPullRequestInput, PostCommentForPullRequestInputDict
from .post_comment_for_pull_request_output import PostCommentForPullRequestOutput, PostCommentForPullRequestOutputDict
from .post_comment_reply_input import PostCommentReplyInput, PostCommentReplyInputDict
from .post_comment_reply_output import PostCommentReplyOutput, PostCommentReplyOutputDict
from .pull_request import PullRequest, PullRequestDict
from .pull_request_created_event_metadata import PullRequestCreatedEventMetadata, PullRequestCreatedEventMetadataDict
from .pull_request_event import PullRequestEvent, PullRequestEventDict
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
from .pull_request_target import PullRequestTarget, PullRequestTargetDict
from .put_comment_reaction_input import PutCommentReactionInput, PutCommentReactionInputDict
from .put_file_entry import PutFileEntry, PutFileEntryDict
from .put_file_input import PutFileInput, PutFileInputDict
from .put_file_output import PutFileOutput, PutFileOutputDict
from .put_repository_triggers_input import PutRepositoryTriggersInput, PutRepositoryTriggersInputDict
from .put_repository_triggers_output import PutRepositoryTriggersOutput, PutRepositoryTriggersOutputDict
from .reaction_for_comment import ReactionForComment, ReactionForCommentDict
from .reaction_value_formats import ReactionValueFormats, ReactionValueFormatsDict
from .replace_content_entry import ReplaceContentEntry, ReplaceContentEntryDict
from .repository_metadata import RepositoryMetadata, RepositoryMetadataDict
from .repository_name_id_pair import RepositoryNameIdPair, RepositoryNameIdPairDict
from .repository_trigger import RepositoryTrigger, RepositoryTriggerDict
from .repository_trigger_execution_failure import (
    RepositoryTriggerExecutionFailure,
    RepositoryTriggerExecutionFailureDict,
)
from .set_file_mode_entry import SetFileModeEntry, SetFileModeEntryDict
from .source_file_specifier import SourceFileSpecifier, SourceFileSpecifierDict
from .sub_module import SubModule, SubModuleDict
from .symbolic_link import SymbolicLink, SymbolicLinkDict
from .tag_resource_input import TagResourceInput, TagResourceInputDict
from .target import Target, TargetDict
from .test_repository_triggers_input import TestRepositoryTriggersInput, TestRepositoryTriggersInputDict
from .test_repository_triggers_output import TestRepositoryTriggersOutput, TestRepositoryTriggersOutputDict
from .untag_resource_input import UntagResourceInput, UntagResourceInputDict
from .update_approval_rule_template_content_input import (
    UpdateApprovalRuleTemplateContentInput,
    UpdateApprovalRuleTemplateContentInputDict,
)
from .update_approval_rule_template_content_output import (
    UpdateApprovalRuleTemplateContentOutput,
    UpdateApprovalRuleTemplateContentOutputDict,
)
from .update_approval_rule_template_description_input import (
    UpdateApprovalRuleTemplateDescriptionInput,
    UpdateApprovalRuleTemplateDescriptionInputDict,
)
from .update_approval_rule_template_description_output import (
    UpdateApprovalRuleTemplateDescriptionOutput,
    UpdateApprovalRuleTemplateDescriptionOutputDict,
)
from .update_approval_rule_template_name_input import (
    UpdateApprovalRuleTemplateNameInput,
    UpdateApprovalRuleTemplateNameInputDict,
)
from .update_approval_rule_template_name_output import (
    UpdateApprovalRuleTemplateNameOutput,
    UpdateApprovalRuleTemplateNameOutputDict,
)
from .update_comment_input import UpdateCommentInput, UpdateCommentInputDict
from .update_comment_output import UpdateCommentOutput, UpdateCommentOutputDict
from .update_default_branch_input import UpdateDefaultBranchInput, UpdateDefaultBranchInputDict
from .update_pull_request_approval_rule_content_input import (
    UpdatePullRequestApprovalRuleContentInput,
    UpdatePullRequestApprovalRuleContentInputDict,
)
from .update_pull_request_approval_rule_content_output import (
    UpdatePullRequestApprovalRuleContentOutput,
    UpdatePullRequestApprovalRuleContentOutputDict,
)
from .update_pull_request_approval_state_input import (
    UpdatePullRequestApprovalStateInput,
    UpdatePullRequestApprovalStateInputDict,
)
from .update_pull_request_description_input import (
    UpdatePullRequestDescriptionInput,
    UpdatePullRequestDescriptionInputDict,
)
from .update_pull_request_description_output import (
    UpdatePullRequestDescriptionOutput,
    UpdatePullRequestDescriptionOutputDict,
)
from .update_pull_request_status_input import UpdatePullRequestStatusInput, UpdatePullRequestStatusInputDict
from .update_pull_request_status_output import UpdatePullRequestStatusOutput, UpdatePullRequestStatusOutputDict
from .update_pull_request_title_input import UpdatePullRequestTitleInput, UpdatePullRequestTitleInputDict
from .update_pull_request_title_output import UpdatePullRequestTitleOutput, UpdatePullRequestTitleOutputDict
from .update_repository_description_input import UpdateRepositoryDescriptionInput, UpdateRepositoryDescriptionInputDict
from .update_repository_encryption_key_input import (
    UpdateRepositoryEncryptionKeyInput,
    UpdateRepositoryEncryptionKeyInputDict,
)
from .update_repository_encryption_key_output import (
    UpdateRepositoryEncryptionKeyOutput,
    UpdateRepositoryEncryptionKeyOutputDict,
)
from .update_repository_name_input import UpdateRepositoryNameInput, UpdateRepositoryNameInputDict
from .user_info import UserInfo, UserInfoDict

__all__ = [
    "enums",
    "ActorDoesNotExistException",
    "ActorDoesNotExistExceptionDict",
    "ActorDoesNotExistExceptionError",
    "ActorDoesNotExistExceptionErrorDict",
    "Approval",
    "ApprovalDict",
    "ApprovalRule",
    "ApprovalRuleContentRequiredException",
    "ApprovalRuleContentRequiredExceptionDict",
    "ApprovalRuleContentRequiredExceptionError",
    "ApprovalRuleContentRequiredExceptionErrorDict",
    "ApprovalRuleDict",
    "ApprovalRuleEventMetadata",
    "ApprovalRuleEventMetadataDict",
    "ApprovalRuleNameRequiredException",
    "ApprovalRuleNameRequiredExceptionDict",
    "ApprovalRuleNameRequiredExceptionError",
    "ApprovalRuleNameRequiredExceptionErrorDict",
    "ApprovalRuleOverriddenEventMetadata",
    "ApprovalRuleOverriddenEventMetadataDict",
    "ApprovalRuleTemplate",
    "ApprovalRuleTemplateContentRequiredException",
    "ApprovalRuleTemplateContentRequiredExceptionDict",
    "ApprovalRuleTemplateContentRequiredExceptionError",
    "ApprovalRuleTemplateContentRequiredExceptionErrorDict",
    "ApprovalRuleTemplateDict",
    "ApprovalRuleTemplateDoesNotExistException",
    "ApprovalRuleTemplateDoesNotExistExceptionDict",
    "ApprovalRuleTemplateDoesNotExistExceptionError",
    "ApprovalRuleTemplateDoesNotExistExceptionErrorDict",
    "ApprovalRuleTemplateInUseException",
    "ApprovalRuleTemplateInUseExceptionDict",
    "ApprovalRuleTemplateInUseExceptionError",
    "ApprovalRuleTemplateInUseExceptionErrorDict",
    "ApprovalStateChangedEventMetadata",
    "ApprovalStateChangedEventMetadataDict",
    "ApprovalStateRequiredException",
    "ApprovalStateRequiredExceptionDict",
    "ApprovalStateRequiredExceptionError",
    "ApprovalStateRequiredExceptionErrorDict",
    "AssociateApprovalRuleTemplateWithRepositoryInput",
    "AssociateApprovalRuleTemplateWithRepositoryInputDict",
    "AuthorDoesNotExistException",
    "AuthorDoesNotExistExceptionDict",
    "AuthorDoesNotExistExceptionError",
    "AuthorDoesNotExistExceptionErrorDict",
    "BatchAssociateApprovalRuleTemplateWithRepositoriesError",
    "BatchAssociateApprovalRuleTemplateWithRepositoriesErrorDict",
    "BatchAssociateApprovalRuleTemplateWithRepositoriesInput",
    "BatchAssociateApprovalRuleTemplateWithRepositoriesInputDict",
    "BatchAssociateApprovalRuleTemplateWithRepositoriesOutput",
    "BatchAssociateApprovalRuleTemplateWithRepositoriesOutputDict",
    "BatchDescribeMergeConflictsError",
    "BatchDescribeMergeConflictsErrorDict",
    "BatchDescribeMergeConflictsInput",
    "BatchDescribeMergeConflictsInputDict",
    "BatchDescribeMergeConflictsOutput",
    "BatchDescribeMergeConflictsOutputDict",
    "BatchDisassociateApprovalRuleTemplateFromRepositoriesError",
    "BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorDict",
    "BatchDisassociateApprovalRuleTemplateFromRepositoriesInput",
    "BatchDisassociateApprovalRuleTemplateFromRepositoriesInputDict",
    "BatchDisassociateApprovalRuleTemplateFromRepositoriesOutput",
    "BatchDisassociateApprovalRuleTemplateFromRepositoriesOutputDict",
    "BatchGetCommitsError",
    "BatchGetCommitsErrorDict",
    "BatchGetCommitsInput",
    "BatchGetCommitsInputDict",
    "BatchGetCommitsOutput",
    "BatchGetCommitsOutputDict",
    "BatchGetRepositoriesError",
    "BatchGetRepositoriesErrorDict",
    "BatchGetRepositoriesInput",
    "BatchGetRepositoriesInputDict",
    "BatchGetRepositoriesOutput",
    "BatchGetRepositoriesOutputDict",
    "BeforeCommitIdAndAfterCommitIdAreSameException",
    "BeforeCommitIdAndAfterCommitIdAreSameExceptionDict",
    "BeforeCommitIdAndAfterCommitIdAreSameExceptionError",
    "BeforeCommitIdAndAfterCommitIdAreSameExceptionErrorDict",
    "BlobIdDoesNotExistException",
    "BlobIdDoesNotExistExceptionDict",
    "BlobIdDoesNotExistExceptionError",
    "BlobIdDoesNotExistExceptionErrorDict",
    "BlobMetadata",
    "BlobMetadataDict",
    "BranchDoesNotExistException",
    "BranchDoesNotExistExceptionDict",
    "BranchDoesNotExistExceptionError",
    "BranchDoesNotExistExceptionErrorDict",
    "BranchInfo",
    "BranchInfoDict",
    "BranchNameExistsException",
    "BranchNameExistsExceptionDict",
    "BranchNameExistsExceptionError",
    "BranchNameExistsExceptionErrorDict",
    "BranchNameRequiredException",
    "BranchNameRequiredExceptionDict",
    "BranchNameRequiredExceptionError",
    "BranchNameRequiredExceptionErrorDict",
    "ClientRequestTokenRequiredException",
    "ClientRequestTokenRequiredExceptionDict",
    "ClientRequestTokenRequiredExceptionError",
    "ClientRequestTokenRequiredExceptionErrorDict",
    "Comment",
    "CommentContentRequiredException",
    "CommentContentRequiredExceptionDict",
    "CommentContentRequiredExceptionError",
    "CommentContentRequiredExceptionErrorDict",
    "CommentDeletedException",
    "CommentDeletedExceptionDict",
    "CommentDeletedExceptionError",
    "CommentDeletedExceptionErrorDict",
    "CommentDict",
    "CommentsForComparedCommit",
    "CommentsForComparedCommitDict",
    "CommentsForPullRequest",
    "CommentsForPullRequestDict",
    "Commit",
    "CommitDict",
    "CommitDoesNotExistException",
    "CommitDoesNotExistExceptionDict",
    "CommitDoesNotExistExceptionError",
    "CommitDoesNotExistExceptionErrorDict",
    "CommitIdDoesNotExistException",
    "CommitIdDoesNotExistExceptionDict",
    "CommitIdDoesNotExistExceptionError",
    "CommitIdDoesNotExistExceptionErrorDict",
    "CommitIdsLimitExceededException",
    "CommitIdsLimitExceededExceptionDict",
    "CommitIdsLimitExceededExceptionError",
    "CommitIdsLimitExceededExceptionErrorDict",
    "CommitMessageLengthExceededException",
    "CommitMessageLengthExceededExceptionDict",
    "CommitMessageLengthExceededExceptionError",
    "CommitMessageLengthExceededExceptionErrorDict",
    "ConcurrentReferenceUpdateException",
    "ConcurrentReferenceUpdateExceptionDict",
    "ConcurrentReferenceUpdateExceptionError",
    "ConcurrentReferenceUpdateExceptionErrorDict",
    "Conflict",
    "ConflictDict",
    "ConflictMetadata",
    "ConflictMetadataDict",
    "ConflictResolution",
    "ConflictResolutionDict",
    "CreateApprovalRuleTemplateInput",
    "CreateApprovalRuleTemplateInputDict",
    "CreateApprovalRuleTemplateOutput",
    "CreateApprovalRuleTemplateOutputDict",
    "CreateBranchInput",
    "CreateBranchInputDict",
    "CreateCommitInput",
    "CreateCommitInputDict",
    "CreateCommitOutput",
    "CreateCommitOutputDict",
    "CreatePullRequestApprovalRuleInput",
    "CreatePullRequestApprovalRuleInputDict",
    "CreatePullRequestApprovalRuleOutput",
    "CreatePullRequestApprovalRuleOutputDict",
    "CreatePullRequestInput",
    "CreatePullRequestInputDict",
    "CreatePullRequestOutput",
    "CreatePullRequestOutputDict",
    "CreateRepositoryInput",
    "CreateRepositoryInputDict",
    "CreateRepositoryOutput",
    "CreateRepositoryOutputDict",
    "CreateUnreferencedMergeCommitInput",
    "CreateUnreferencedMergeCommitInputDict",
    "CreateUnreferencedMergeCommitOutput",
    "CreateUnreferencedMergeCommitOutputDict",
    "DeleteApprovalRuleTemplateInput",
    "DeleteApprovalRuleTemplateInputDict",
    "DeleteApprovalRuleTemplateOutput",
    "DeleteApprovalRuleTemplateOutputDict",
    "DeleteBranchInput",
    "DeleteBranchInputDict",
    "DeleteBranchOutput",
    "DeleteBranchOutputDict",
    "DeleteCommentContentInput",
    "DeleteCommentContentInputDict",
    "DeleteCommentContentOutput",
    "DeleteCommentContentOutputDict",
    "DeleteFileEntry",
    "DeleteFileEntryDict",
    "DeleteFileInput",
    "DeleteFileInputDict",
    "DeleteFileOutput",
    "DeleteFileOutputDict",
    "DeletePullRequestApprovalRuleInput",
    "DeletePullRequestApprovalRuleInputDict",
    "DeletePullRequestApprovalRuleOutput",
    "DeletePullRequestApprovalRuleOutputDict",
    "DeleteRepositoryInput",
    "DeleteRepositoryInputDict",
    "DeleteRepositoryOutput",
    "DeleteRepositoryOutputDict",
    "DescribeMergeConflictsInput",
    "DescribeMergeConflictsInputDict",
    "DescribeMergeConflictsOutput",
    "DescribeMergeConflictsOutputDict",
    "DescribePullRequestEventsInput",
    "DescribePullRequestEventsInputDict",
    "DescribePullRequestEventsOutput",
    "DescribePullRequestEventsOutputDict",
    "DiffChange",
    "DiffChangeDict",
    "DiffHunk",
    "DiffHunkDict",
    "Difference",
    "DifferenceDict",
    "DisassociateApprovalRuleTemplateFromRepositoryInput",
    "DisassociateApprovalRuleTemplateFromRepositoryInputDict",
    "EncryptionIntegrityChecksFailedException",
    "EncryptionIntegrityChecksFailedExceptionDict",
    "EncryptionIntegrityChecksFailedExceptionError",
    "EncryptionIntegrityChecksFailedExceptionErrorDict",
    "EncryptionKeyAccessDeniedException",
    "EncryptionKeyAccessDeniedExceptionDict",
    "EncryptionKeyAccessDeniedExceptionError",
    "EncryptionKeyAccessDeniedExceptionErrorDict",
    "EvaluatePullRequestApprovalRulesInput",
    "EvaluatePullRequestApprovalRulesInputDict",
    "EvaluatePullRequestApprovalRulesOutput",
    "EvaluatePullRequestApprovalRulesOutputDict",
    "Evaluation",
    "EvaluationDict",
    "File",
    "FileDict",
    "FileMetadata",
    "FileMetadataDict",
    "FileModes",
    "FileModesDict",
    "FileSizes",
    "FileSizesDict",
    "FileVersion",
    "FileVersionDict",
    "Folder",
    "FolderDict",
    "GetApprovalRuleTemplateInput",
    "GetApprovalRuleTemplateInputDict",
    "GetApprovalRuleTemplateOutput",
    "GetApprovalRuleTemplateOutputDict",
    "GetBlobDifferencesInput",
    "GetBlobDifferencesInputDict",
    "GetBlobDifferencesOutput",
    "GetBlobDifferencesOutputDict",
    "GetBlobInput",
    "GetBlobInputDict",
    "GetBlobOutput",
    "GetBlobOutputDict",
    "GetBranchInput",
    "GetBranchInputDict",
    "GetBranchOutput",
    "GetBranchOutputDict",
    "GetCommentInput",
    "GetCommentInputDict",
    "GetCommentOutput",
    "GetCommentOutputDict",
    "GetCommentReactionsInput",
    "GetCommentReactionsInputDict",
    "GetCommentReactionsOutput",
    "GetCommentReactionsOutputDict",
    "GetCommentsForComparedCommitInput",
    "GetCommentsForComparedCommitInputDict",
    "GetCommentsForComparedCommitOutput",
    "GetCommentsForComparedCommitOutputDict",
    "GetCommentsForPullRequestInput",
    "GetCommentsForPullRequestInputDict",
    "GetCommentsForPullRequestOutput",
    "GetCommentsForPullRequestOutputDict",
    "GetCommitInput",
    "GetCommitInputDict",
    "GetCommitOutput",
    "GetCommitOutputDict",
    "GetDifferencesInput",
    "GetDifferencesInputDict",
    "GetDifferencesOutput",
    "GetDifferencesOutputDict",
    "GetFileInput",
    "GetFileInputDict",
    "GetFileOutput",
    "GetFileOutputDict",
    "GetFolderInput",
    "GetFolderInputDict",
    "GetFolderOutput",
    "GetFolderOutputDict",
    "GetMergeCommitInput",
    "GetMergeCommitInputDict",
    "GetMergeCommitOutput",
    "GetMergeCommitOutputDict",
    "GetMergeConflictsInput",
    "GetMergeConflictsInputDict",
    "GetMergeConflictsOutput",
    "GetMergeConflictsOutputDict",
    "GetMergeOptionsInput",
    "GetMergeOptionsInputDict",
    "GetMergeOptionsOutput",
    "GetMergeOptionsOutputDict",
    "GetPullRequestApprovalStatesInput",
    "GetPullRequestApprovalStatesInputDict",
    "GetPullRequestApprovalStatesOutput",
    "GetPullRequestApprovalStatesOutputDict",
    "GetPullRequestInput",
    "GetPullRequestInputDict",
    "GetPullRequestOutput",
    "GetPullRequestOutputDict",
    "GetPullRequestOverrideStateInput",
    "GetPullRequestOverrideStateInputDict",
    "GetPullRequestOverrideStateOutput",
    "GetPullRequestOverrideStateOutputDict",
    "GetRepositoryInput",
    "GetRepositoryInputDict",
    "GetRepositoryOutput",
    "GetRepositoryOutputDict",
    "GetRepositoryTriggersInput",
    "GetRepositoryTriggersInputDict",
    "GetRepositoryTriggersOutput",
    "GetRepositoryTriggersOutputDict",
    "InvalidContinuationTokenException",
    "InvalidContinuationTokenExceptionDict",
    "InvalidContinuationTokenExceptionError",
    "InvalidContinuationTokenExceptionErrorDict",
    "InvalidDescriptionException",
    "InvalidDescriptionExceptionDict",
    "InvalidDescriptionExceptionError",
    "InvalidDescriptionExceptionErrorDict",
    "InvalidPullRequestIdException",
    "InvalidPullRequestIdExceptionDict",
    "InvalidPullRequestIdExceptionError",
    "InvalidPullRequestIdExceptionErrorDict",
    "InvalidRepositoryNameException",
    "InvalidRepositoryNameExceptionDict",
    "InvalidRepositoryNameExceptionError",
    "InvalidRepositoryNameExceptionErrorDict",
    "IsBinaryFile",
    "IsBinaryFileDict",
    "ListApprovalRuleTemplatesInput",
    "ListApprovalRuleTemplatesInputDict",
    "ListApprovalRuleTemplatesOutput",
    "ListApprovalRuleTemplatesOutputDict",
    "ListAssociatedApprovalRuleTemplatesForRepositoryInput",
    "ListAssociatedApprovalRuleTemplatesForRepositoryInputDict",
    "ListAssociatedApprovalRuleTemplatesForRepositoryOutput",
    "ListAssociatedApprovalRuleTemplatesForRepositoryOutputDict",
    "ListBranchesInput",
    "ListBranchesInputDict",
    "ListBranchesOutput",
    "ListBranchesOutputDict",
    "ListFileCommitHistoryRequest",
    "ListFileCommitHistoryRequestDict",
    "ListFileCommitHistoryResponse",
    "ListFileCommitHistoryResponseDict",
    "ListPullRequestsInput",
    "ListPullRequestsInputDict",
    "ListPullRequestsOutput",
    "ListPullRequestsOutputDict",
    "ListRepositoriesForApprovalRuleTemplateInput",
    "ListRepositoriesForApprovalRuleTemplateInputDict",
    "ListRepositoriesForApprovalRuleTemplateOutput",
    "ListRepositoriesForApprovalRuleTemplateOutputDict",
    "ListRepositoriesInput",
    "ListRepositoriesInputDict",
    "ListRepositoriesOutput",
    "ListRepositoriesOutputDict",
    "ListTagsForResourceInput",
    "ListTagsForResourceInputDict",
    "ListTagsForResourceOutput",
    "ListTagsForResourceOutputDict",
    "Location",
    "LocationDict",
    "MergeBranchesByFastForwardInput",
    "MergeBranchesByFastForwardInputDict",
    "MergeBranchesByFastForwardOutput",
    "MergeBranchesByFastForwardOutputDict",
    "MergeBranchesBySquashInput",
    "MergeBranchesBySquashInputDict",
    "MergeBranchesBySquashOutput",
    "MergeBranchesBySquashOutputDict",
    "MergeBranchesByThreeWayInput",
    "MergeBranchesByThreeWayInputDict",
    "MergeBranchesByThreeWayOutput",
    "MergeBranchesByThreeWayOutputDict",
    "MergeHunk",
    "MergeHunkDetail",
    "MergeHunkDetailDict",
    "MergeHunkDict",
    "MergeMetadata",
    "MergeMetadataDict",
    "MergeOperations",
    "MergeOperationsDict",
    "MergePullRequestByFastForwardInput",
    "MergePullRequestByFastForwardInputDict",
    "MergePullRequestByFastForwardOutput",
    "MergePullRequestByFastForwardOutputDict",
    "MergePullRequestBySquashInput",
    "MergePullRequestBySquashInputDict",
    "MergePullRequestBySquashOutput",
    "MergePullRequestBySquashOutputDict",
    "MergePullRequestByThreeWayInput",
    "MergePullRequestByThreeWayInputDict",
    "MergePullRequestByThreeWayOutput",
    "MergePullRequestByThreeWayOutputDict",
    "ObjectTypes",
    "ObjectTypesDict",
    "OriginApprovalRuleTemplate",
    "OriginApprovalRuleTemplateDict",
    "OverridePullRequestApprovalRulesInput",
    "OverridePullRequestApprovalRulesInputDict",
    "PostCommentForComparedCommitInput",
    "PostCommentForComparedCommitInputDict",
    "PostCommentForComparedCommitOutput",
    "PostCommentForComparedCommitOutputDict",
    "PostCommentForPullRequestInput",
    "PostCommentForPullRequestInputDict",
    "PostCommentForPullRequestOutput",
    "PostCommentForPullRequestOutputDict",
    "PostCommentReplyInput",
    "PostCommentReplyInputDict",
    "PostCommentReplyOutput",
    "PostCommentReplyOutputDict",
    "PullRequest",
    "PullRequestCreatedEventMetadata",
    "PullRequestCreatedEventMetadataDict",
    "PullRequestDict",
    "PullRequestEvent",
    "PullRequestEventDict",
    "PullRequestMergedStateChangedEventMetadata",
    "PullRequestMergedStateChangedEventMetadataDict",
    "PullRequestSourceReferenceUpdatedEventMetadata",
    "PullRequestSourceReferenceUpdatedEventMetadataDict",
    "PullRequestStatusChangedEventMetadata",
    "PullRequestStatusChangedEventMetadataDict",
    "PullRequestTarget",
    "PullRequestTargetDict",
    "PutCommentReactionInput",
    "PutCommentReactionInputDict",
    "PutFileEntry",
    "PutFileEntryDict",
    "PutFileInput",
    "PutFileInputDict",
    "PutFileOutput",
    "PutFileOutputDict",
    "PutRepositoryTriggersInput",
    "PutRepositoryTriggersInputDict",
    "PutRepositoryTriggersOutput",
    "PutRepositoryTriggersOutputDict",
    "ReactionForComment",
    "ReactionForCommentDict",
    "ReactionValueFormats",
    "ReactionValueFormatsDict",
    "ReplaceContentEntry",
    "ReplaceContentEntryDict",
    "RepositoryMetadata",
    "RepositoryMetadataDict",
    "RepositoryNameIdPair",
    "RepositoryNameIdPairDict",
    "RepositoryTrigger",
    "RepositoryTriggerDict",
    "RepositoryTriggerExecutionFailure",
    "RepositoryTriggerExecutionFailureDict",
    "SetFileModeEntry",
    "SetFileModeEntryDict",
    "SourceFileSpecifier",
    "SourceFileSpecifierDict",
    "SubModule",
    "SubModuleDict",
    "SymbolicLink",
    "SymbolicLinkDict",
    "TagResourceInput",
    "TagResourceInputDict",
    "Target",
    "TargetDict",
    "TestRepositoryTriggersInput",
    "TestRepositoryTriggersInputDict",
    "TestRepositoryTriggersOutput",
    "TestRepositoryTriggersOutputDict",
    "UntagResourceInput",
    "UntagResourceInputDict",
    "UpdateApprovalRuleTemplateContentInput",
    "UpdateApprovalRuleTemplateContentInputDict",
    "UpdateApprovalRuleTemplateContentOutput",
    "UpdateApprovalRuleTemplateContentOutputDict",
    "UpdateApprovalRuleTemplateDescriptionInput",
    "UpdateApprovalRuleTemplateDescriptionInputDict",
    "UpdateApprovalRuleTemplateDescriptionOutput",
    "UpdateApprovalRuleTemplateDescriptionOutputDict",
    "UpdateApprovalRuleTemplateNameInput",
    "UpdateApprovalRuleTemplateNameInputDict",
    "UpdateApprovalRuleTemplateNameOutput",
    "UpdateApprovalRuleTemplateNameOutputDict",
    "UpdateCommentInput",
    "UpdateCommentInputDict",
    "UpdateCommentOutput",
    "UpdateCommentOutputDict",
    "UpdateDefaultBranchInput",
    "UpdateDefaultBranchInputDict",
    "UpdatePullRequestApprovalRuleContentInput",
    "UpdatePullRequestApprovalRuleContentInputDict",
    "UpdatePullRequestApprovalRuleContentOutput",
    "UpdatePullRequestApprovalRuleContentOutputDict",
    "UpdatePullRequestApprovalStateInput",
    "UpdatePullRequestApprovalStateInputDict",
    "UpdatePullRequestDescriptionInput",
    "UpdatePullRequestDescriptionInputDict",
    "UpdatePullRequestDescriptionOutput",
    "UpdatePullRequestDescriptionOutputDict",
    "UpdatePullRequestStatusInput",
    "UpdatePullRequestStatusInputDict",
    "UpdatePullRequestStatusOutput",
    "UpdatePullRequestStatusOutputDict",
    "UpdatePullRequestTitleInput",
    "UpdatePullRequestTitleInputDict",
    "UpdatePullRequestTitleOutput",
    "UpdatePullRequestTitleOutputDict",
    "UpdateRepositoryDescriptionInput",
    "UpdateRepositoryDescriptionInputDict",
    "UpdateRepositoryEncryptionKeyInput",
    "UpdateRepositoryEncryptionKeyInputDict",
    "UpdateRepositoryEncryptionKeyOutput",
    "UpdateRepositoryEncryptionKeyOutputDict",
    "UpdateRepositoryNameInput",
    "UpdateRepositoryNameInputDict",
    "UserInfo",
    "UserInfoDict",
]
