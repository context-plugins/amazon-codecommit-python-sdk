from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.create_pull_request_approval_rule_error import (
    CreatePullRequestApprovalRuleErrorBody,
    create_pull_request_approval_rule_error_mapper,
)
from ..errors.create_unreferenced_merge_commit_error import (
    CreateUnreferencedMergeCommitErrorBody,
    create_unreferenced_merge_commit_error_mapper,
)
from ..errors.delete_comment_content_error import DeleteCommentContentErrorBody, delete_comment_content_error_mapper
from ..errors.delete_pull_request_approval_rule_error import (
    DeletePullRequestApprovalRuleErrorBody,
    delete_pull_request_approval_rule_error_mapper,
)
from ..errors.describe_pull_request_events_error import (
    DescribePullRequestEventsErrorBody,
    describe_pull_request_events_error_mapper,
)
from ..errors.evaluate_pull_request_approval_rules_error import (
    EvaluatePullRequestApprovalRulesErrorBody,
    evaluate_pull_request_approval_rules_error_mapper,
)
from ..errors.get_blob_differences_error import GetBlobDifferencesErrorBody, get_blob_differences_error_mapper
from ..errors.get_blob_error import GetBlobErrorBody, get_blob_error_mapper
from ..errors.get_comment_reactions_error import GetCommentReactionsErrorBody, get_comment_reactions_error_mapper
from ..errors.get_differences_error import GetDifferencesErrorBody, get_differences_error_mapper
from ..errors.get_folder_error import GetFolderErrorBody, get_folder_error_mapper
from ..errors.get_merge_commit_error import GetMergeCommitErrorBody, get_merge_commit_error_mapper
from ..errors.get_merge_options_error import GetMergeOptionsErrorBody, get_merge_options_error_mapper
from ..errors.get_pull_request_approval_states_error import (
    GetPullRequestApprovalStatesErrorBody,
    get_pull_request_approval_states_error_mapper,
)
from ..errors.get_pull_request_override_state_error import (
    GetPullRequestOverrideStateErrorBody,
    get_pull_request_override_state_error_mapper,
)
from ..errors.list_associated_approval_rule_templates_for_repository_error import (
    ListAssociatedApprovalRuleTemplatesForRepositoryErrorBody,
    list_associated_approval_rule_templates_for_repository_error_mapper,
)
from ..errors.list_branches_error import ListBranchesErrorBody, list_branches_error_mapper
from ..errors.list_file_commit_history_error import (
    ListFileCommitHistoryErrorBody,
    list_file_commit_history_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.merge_branches_by_fast_forward_error import (
    MergeBranchesByFastForwardErrorBody,
    merge_branches_by_fast_forward_error_mapper,
)
from ..errors.merge_branches_by_squash_error import (
    MergeBranchesBySquashErrorBody,
    merge_branches_by_squash_error_mapper,
)
from ..errors.merge_branches_by_three_way_error import (
    MergeBranchesByThreeWayErrorBody,
    merge_branches_by_three_way_error_mapper,
)
from ..errors.merge_pull_request_by_fast_forward_error import (
    MergePullRequestByFastForwardErrorBody,
    merge_pull_request_by_fast_forward_error_mapper,
)
from ..errors.merge_pull_request_by_squash_error import (
    MergePullRequestBySquashErrorBody,
    merge_pull_request_by_squash_error_mapper,
)
from ..errors.merge_pull_request_by_three_way_error import (
    MergePullRequestByThreeWayErrorBody,
    merge_pull_request_by_three_way_error_mapper,
)
from ..errors.override_pull_request_approval_rules_error import (
    OverridePullRequestApprovalRulesErrorBody,
    override_pull_request_approval_rules_error_mapper,
)
from ..errors.post_comment_for_compared_commit_error import (
    PostCommentForComparedCommitErrorBody,
    post_comment_for_compared_commit_error_mapper,
)
from ..errors.post_comment_for_pull_request_error import (
    PostCommentForPullRequestErrorBody,
    post_comment_for_pull_request_error_mapper,
)
from ..errors.post_comment_reply_error import PostCommentReplyErrorBody, post_comment_reply_error_mapper
from ..errors.put_comment_reaction_error import PutCommentReactionErrorBody, put_comment_reaction_error_mapper
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_approval_rule_template_content_error import (
    UpdateApprovalRuleTemplateContentErrorBody,
    update_approval_rule_template_content_error_mapper,
)
from ..errors.update_approval_rule_template_description_error import (
    UpdateApprovalRuleTemplateDescriptionErrorBody,
    update_approval_rule_template_description_error_mapper,
)
from ..errors.update_approval_rule_template_name_error import (
    UpdateApprovalRuleTemplateNameErrorBody,
    update_approval_rule_template_name_error_mapper,
)
from ..errors.update_default_branch_error import UpdateDefaultBranchErrorBody, update_default_branch_error_mapper
from ..errors.update_pull_request_approval_rule_content_error import (
    UpdatePullRequestApprovalRuleContentErrorBody,
    update_pull_request_approval_rule_content_error_mapper,
)
from ..errors.update_pull_request_approval_state_error import (
    UpdatePullRequestApprovalStateErrorBody,
    update_pull_request_approval_state_error_mapper,
)
from ..errors.update_pull_request_description_error import (
    UpdatePullRequestDescriptionErrorBody,
    update_pull_request_description_error_mapper,
)
from ..errors.update_pull_request_status_error import (
    UpdatePullRequestStatusErrorBody,
    update_pull_request_status_error_mapper,
)
from ..errors.update_pull_request_title_error import (
    UpdatePullRequestTitleErrorBody,
    update_pull_request_title_error_mapper,
)
from ..errors.update_repository_description_error import (
    UpdateRepositoryDescriptionErrorBody,
    update_repository_description_error_mapper,
)
from ..errors.update_repository_encryption_key_error import (
    UpdateRepositoryEncryptionKeyErrorBody,
    update_repository_encryption_key_error_mapper,
)
from ..errors.update_repository_name_error import UpdateRepositoryNameErrorBody, update_repository_name_error_mapper
from ..models.enums.x_amz_target_aws_code_commit_operations_api import XAmzTargetAwsCodeCommitOperationsApiOrStr
from ..models.enums.x_amz_target_create_pull_request_approval_rule import XAmzTargetCreatePullRequestApprovalRuleOrStr
from ..models.enums.x_amz_target_create_unreferenced_merge_commit import XAmzTargetCreateUnreferencedMergeCommitOrStr
from ..models.enums.x_amz_target_delete_comment_content import XAmzTargetDeleteCommentContentOrStr
from ..models.enums.x_amz_target_delete_pull_request_approval_rule import XAmzTargetDeletePullRequestApprovalRuleOrStr
from ..models.enums.x_amz_target_describe_pull_request_events import XAmzTargetDescribePullRequestEventsOrStr
from ..models.enums.x_amz_target_get_blob import XAmzTargetGetBlobOrStr
from ..models.enums.x_amz_target_get_blob_differences import XAmzTargetGetBlobDifferencesOrStr
from ..models.enums.x_amz_target_get_comment_reactions import XAmzTargetGetCommentReactionsOrStr
from ..models.enums.x_amz_target_get_differences import XAmzTargetGetDifferencesOrStr
from ..models.enums.x_amz_target_get_folder import XAmzTargetGetFolderOrStr
from ..models.enums.x_amz_target_get_merge_commit import XAmzTargetGetMergeCommitOrStr
from ..models.enums.x_amz_target_get_merge_options import XAmzTargetGetMergeOptionsOrStr
from ..models.enums.x_amz_target_get_pull_request_approval_states import XAmzTargetGetPullRequestApprovalStatesOrStr
from ..models.enums.x_amz_target_get_pull_request_override_state import XAmzTargetGetPullRequestOverrideStateOrStr
from ..models.enums.x_amz_target_list_associated_approval_rule_templates_for_repository import (
    XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr,
)
from ..models.enums.x_amz_target_list_branches import XAmzTargetListBranchesOrStr
from ..models.enums.x_amz_target_list_file_commit_history import XAmzTargetListFileCommitHistoryOrStr
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_merge_branches_by_fast_forward import XAmzTargetMergeBranchesByFastForwardOrStr
from ..models.enums.x_amz_target_merge_branches_by_squash import XAmzTargetMergeBranchesBySquashOrStr
from ..models.enums.x_amz_target_merge_branches_by_three_way import XAmzTargetMergeBranchesByThreeWayOrStr
from ..models.enums.x_amz_target_merge_pull_request_by_fast_forward import XAmzTargetMergePullRequestByFastForwardOrStr
from ..models.enums.x_amz_target_merge_pull_request_by_squash import XAmzTargetMergePullRequestBySquashOrStr
from ..models.enums.x_amz_target_merge_pull_request_by_three_way import XAmzTargetMergePullRequestByThreeWayOrStr
from ..models.enums.x_amz_target_override_pull_request_approval_rules import (
    XAmzTargetOverridePullRequestApprovalRulesOrStr,
)
from ..models.enums.x_amz_target_post_comment_for_compared_commit import XAmzTargetPostCommentForComparedCommitOrStr
from ..models.enums.x_amz_target_post_comment_for_pull_request import XAmzTargetPostCommentForPullRequestOrStr
from ..models.enums.x_amz_target_post_comment_reply import XAmzTargetPostCommentReplyOrStr
from ..models.enums.x_amz_target_put_comment_reaction import XAmzTargetPutCommentReactionOrStr
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_approval_rule_template_content import (
    XAmzTargetUpdateApprovalRuleTemplateContentOrStr,
)
from ..models.enums.x_amz_target_update_approval_rule_template_description import (
    XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr,
)
from ..models.enums.x_amz_target_update_approval_rule_template_name import XAmzTargetUpdateApprovalRuleTemplateNameOrStr
from ..models.enums.x_amz_target_update_default_branch import XAmzTargetUpdateDefaultBranchOrStr
from ..models.enums.x_amz_target_update_pull_request_approval_rule_content import (
    XAmzTargetUpdatePullRequestApprovalRuleContentOrStr,
)
from ..models.enums.x_amz_target_update_pull_request_approval_state import XAmzTargetUpdatePullRequestApprovalStateOrStr
from ..models.enums.x_amz_target_update_pull_request_description import XAmzTargetUpdatePullRequestDescriptionOrStr
from ..models.enums.x_amz_target_update_pull_request_status import XAmzTargetUpdatePullRequestStatusOrStr
from ..models.enums.x_amz_target_update_pull_request_title import XAmzTargetUpdatePullRequestTitleOrStr
from ..models.enums.x_amz_target_update_repository_description import XAmzTargetUpdateRepositoryDescriptionOrStr
from ..models.enums.x_amz_target_update_repository_encryption_key import XAmzTargetUpdateRepositoryEncryptionKeyOrStr
from ..models.enums.x_amz_target_update_repository_name import XAmzTargetUpdateRepositoryNameOrStr
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def create_pull_request_approval_rule(
        self,
        x_amz_target: XAmzTargetCreatePullRequestApprovalRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an approval rule for a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleContentRequiredException; ApprovalRuleNameAlreadyExistsException;
                ApprovalRuleNameRequiredException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException; InvalidApprovalRuleContentException;
                InvalidApprovalRuleNameException; InvalidPullRequestIdException; NumberOfRulesExceededException;
                PullRequestAlreadyClosedException; PullRequestDoesNotExistException; PullRequestIdRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_pull_request_approval_rule(x_amz_target, request_options=request_options)
        )

    def create_unreferenced_merge_commit(
        self,
        x_amz_target: XAmzTargetCreateUnreferencedMergeCommitOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an unreferenced commit that represents the result of merging two branches using a specified merge
        strategy. This can help you determine the outcome of a potential merge. This API cannot be used with the
        fast-forward merge strategy because that strategy does not create a merge commit. This unreferenced merge commit
        can only be accessed using the GetCommit API or through git commands such as git fetch. To retrieve this commit,
        you must specify its commit ID or otherwise reference it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitMessageLengthExceededException; CommitRequiredException;
                ConcurrentReferenceUpdateException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileContentSizeLimitExceededException; FileModeRequiredException;
                FolderContentSizeLimitExceededException; InvalidCommitException; InvalidConflictDetailLevelException;
                InvalidConflictResolutionException; InvalidConflictResolutionStrategyException; InvalidEmailException;
                InvalidFileModeException; InvalidMergeOptionException; InvalidPathException;
                InvalidReplacementContentException; InvalidReplacementTypeException; InvalidRepositoryNameException;
                ManualMergeRequiredException; MaximumConflictResolutionEntriesExceededException;
                MaximumFileContentToLoadExceededException; MaximumItemsToCompareExceededException;
                MergeOptionRequiredException; MultipleConflictResolutionEntriesException; NameLengthExceededException;
                PathRequiredException; ReplacementContentRequiredException; ReplacementTypeRequiredException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException; TipsDivergenceExceededException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_unreferenced_merge_commit(x_amz_target, request_options=request_options)
        )

    def delete_comment_content(
        self, x_amz_target: XAmzTargetDeleteCommentContentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the content of a comment made on a change, file, or commit in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommentDeletedException; CommentDoesNotExistException; CommentIdRequiredException;
                InvalidCommentIdException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_comment_content(x_amz_target, request_options=request_options))

    def delete_pull_request_approval_rule(
        self,
        x_amz_target: XAmzTargetDeletePullRequestApprovalRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an approval rule from a specified pull request. Approval rules can be deleted from a pull request
        only if the pull request is open, and if the approval rule was created specifically for a pull request and not
        generated from an approval rule template associated with the repository where the pull request was created. You
        cannot delete an approval rule from a merged or closed pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleNameRequiredException; CannotDeleteApprovalRuleFromTemplateException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidApprovalRuleNameException; InvalidPullRequestIdException;
                PullRequestAlreadyClosedException; PullRequestDoesNotExistException; PullRequestIdRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_pull_request_approval_rule(x_amz_target, request_options=request_options)
        )

    def describe_pull_request_events(
        self,
        x_amz_target: XAmzTargetDescribePullRequestEventsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about one or more pull request events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActorDoesNotExistException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException; InvalidActorArnException;
                InvalidContinuationTokenException; InvalidMaxResultsException; InvalidPullRequestEventTypeException;
                InvalidPullRequestIdException; PullRequestDoesNotExistException; PullRequestIdRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.describe_pull_request_events(x_amz_target, request_options=request_options)
        )

    def evaluate_pull_request_approval_rules(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Evaluates whether a pull request has met all the conditions specified in its associated approval rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidPullRequestIdException; InvalidRevisionIdException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; RevisionIdRequiredException; RevisionNotCurrentException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.evaluate_pull_request_approval_rules(x_amz_target, request_options=request_options)
        )

    def get_blob(
        self, x_amz_target: XAmzTargetGetBlobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the base-64 encoded content of an individual blob in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BlobIdDoesNotExistException; BlobIdRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileTooLargeException; InvalidBlobIdException; InvalidRepositoryNameException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_blob(x_amz_target, request_options=request_options))

    def get_blob_differences(
        self, x_amz_target: XAmzTargetGetBlobDifferencesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a structured, line-level diff between two blob versions in a repository. The diff is returned as an
        ordered list of hunks, where each hunk represents a contiguous run of changed lines together with any
        surrounding unchanged context lines. Results are paginated. Use MaxResults and NextToken to retrieve additional
        pages. For the typical usage workflow, see GetDifferences.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BlobIdDoesNotExistException; BlobIdRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileTooLargeException; InvalidBlobIdException; InvalidContinuationTokenException;
                InvalidMaxResultsException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; ValidationException EncryptionIntegrityChecksFailedException ``error``
                is ``RawError``."""
        return unwrap(self._with_raw_response.get_blob_differences(x_amz_target, request_options=request_options))

    def get_comment_reactions(
        self, x_amz_target: XAmzTargetGetCommentReactionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about reactions to a specified comment ID. Reactions from users who have been deleted
        will not be included in the count.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommentDeletedException; CommentDoesNotExistException; CommentIdRequiredException;
                InvalidCommentIdException; InvalidContinuationTokenException; InvalidMaxResultsException;
                InvalidReactionUserArnException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_comment_reactions(x_amz_target, request_options=request_options))

    def get_differences(
        self, x_amz_target: XAmzTargetGetDifferencesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the differences in a valid commit specifier (such as a branch, tag, HEAD, commit
        ID, or other fully qualified reference). Results can be limited to a specified path. For line-level diff
        details, pass the beforeBlob.blobId and afterBlob.blobId values from a Difference object to GetBlobDifferences.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitException; InvalidCommitIdException; InvalidContinuationTokenException;
                InvalidMaxResultsException; InvalidPathException; InvalidRepositoryNameException;
                PathDoesNotExistException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_differences(x_amz_target, request_options=request_options))

    def get_folder(
        self, x_amz_target: XAmzTargetGetFolderOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the contents of a specified folder in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException; FolderDoesNotExistException;
                InvalidCommitException; InvalidPathException; InvalidRepositoryNameException; PathRequiredException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_folder(x_amz_target, request_options=request_options))

    def get_merge_commit(
        self, x_amz_target: XAmzTargetGetMergeCommitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specified merge commit.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitException; InvalidConflictDetailLevelException; InvalidConflictResolutionStrategyException;
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_merge_commit(x_amz_target, request_options=request_options))

    def get_merge_options(
        self, x_amz_target: XAmzTargetGetMergeOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the merge options available for merging two specified branches. For details about
        why a merge option is not available, use GetMergeConflicts or DescribeMergeConflicts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitException; InvalidConflictDetailLevelException; InvalidConflictResolutionStrategyException;
                InvalidRepositoryNameException; MaximumFileContentToLoadExceededException;
                MaximumItemsToCompareExceededException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; TipsDivergenceExceededException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_merge_options(x_amz_target, request_options=request_options))

    def get_pull_request_approval_states(
        self,
        x_amz_target: XAmzTargetGetPullRequestApprovalStatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the approval states for a specified pull request. Approval states only apply to pull
        requests that have one or more approval rules applied to them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidPullRequestIdException; InvalidRevisionIdException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; RevisionIdRequiredException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_pull_request_approval_states(x_amz_target, request_options=request_options)
        )

    def get_pull_request_override_state(
        self,
        x_amz_target: XAmzTargetGetPullRequestOverrideStateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about whether approval rules have been set aside (overridden) for a pull request, and if
        so, the Amazon Resource Name (ARN) of the user or identity that overrode the rules and their requirements for
        the pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidPullRequestIdException; InvalidRevisionIdException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; RevisionIdRequiredException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_pull_request_override_state(x_amz_target, request_options=request_options)
        )

    def list_associated_approval_rule_templates_for_repository(
        self,
        x_amz_target: XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all approval rule templates that are associated with a specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidContinuationTokenException; InvalidMaxResultsException; InvalidRepositoryNameException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_associated_approval_rule_templates_for_repository(
                x_amz_target, request_options=request_options
            ),
        )

    def list_branches(
        self, x_amz_target: XAmzTargetListBranchesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about one or more branches in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidContinuationTokenException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_branches(x_amz_target, request_options=request_options))

    def list_file_commit_history(
        self, x_amz_target: XAmzTargetListFileCommitHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves a list of commits and changes to a specified file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitException; InvalidContinuationTokenException; InvalidMaxResultsException;
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                TipsDivergenceExceededException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_file_commit_history(x_amz_target, request_options=request_options))

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about Amazon Web Servicestags for a specified Amazon Resource Name (ARN) in CodeCommit. For
        a list of valid resources in CodeCommit, see CodeCommit Resources and Operations in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRepositoryNameException; InvalidResourceArnException; RepositoryDoesNotExistException;
                ResourceArnRequiredException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def merge_branches_by_fast_forward(
        self,
        x_amz_target: XAmzTargetMergeBranchesByFastForwardOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Merges two branches using the fast-forward merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchDoesNotExistException; BranchNameIsTagNameException; BranchNameRequiredException;
                CommitDoesNotExistException; CommitRequiredException; ConcurrentReferenceUpdateException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidBranchNameException; InvalidCommitException;
                InvalidRepositoryNameException; InvalidTargetBranchException; ManualMergeRequiredException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException; TipsDivergenceExceededException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.merge_branches_by_fast_forward(x_amz_target, request_options=request_options)
        )

    def merge_branches_by_squash(
        self, x_amz_target: XAmzTargetMergeBranchesBySquashOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Merges two branches using the squash merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchDoesNotExistException; BranchNameIsTagNameException; BranchNameRequiredException;
                CommitDoesNotExistException; CommitMessageLengthExceededException; CommitRequiredException;
                ConcurrentReferenceUpdateException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileContentSizeLimitExceededException; FileModeRequiredException;
                FolderContentSizeLimitExceededException; InvalidBranchNameException; InvalidCommitException;
                InvalidConflictDetailLevelException; InvalidConflictResolutionException;
                InvalidConflictResolutionStrategyException; InvalidEmailException; InvalidFileModeException;
                InvalidPathException; InvalidReplacementContentException; InvalidReplacementTypeException;
                InvalidRepositoryNameException; InvalidTargetBranchException; ManualMergeRequiredException;
                MaximumConflictResolutionEntriesExceededException; MaximumFileContentToLoadExceededException;
                MaximumItemsToCompareExceededException; MultipleConflictResolutionEntriesException;
                NameLengthExceededException; PathRequiredException; ReplacementContentRequiredException;
                ReplacementTypeRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                TipsDivergenceExceededException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.merge_branches_by_squash(x_amz_target, request_options=request_options))

    def merge_branches_by_three_way(
        self,
        x_amz_target: XAmzTargetMergeBranchesByThreeWayOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Merges two specified branches using the three-way merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchDoesNotExistException; BranchNameIsTagNameException; BranchNameRequiredException;
                CommitDoesNotExistException; CommitMessageLengthExceededException; CommitRequiredException;
                ConcurrentReferenceUpdateException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileContentSizeLimitExceededException; FileModeRequiredException;
                FolderContentSizeLimitExceededException; InvalidBranchNameException; InvalidCommitException;
                InvalidConflictDetailLevelException; InvalidConflictResolutionException;
                InvalidConflictResolutionStrategyException; InvalidEmailException; InvalidFileModeException;
                InvalidPathException; InvalidReplacementContentException; InvalidReplacementTypeException;
                InvalidRepositoryNameException; InvalidTargetBranchException; ManualMergeRequiredException;
                MaximumConflictResolutionEntriesExceededException; MaximumFileContentToLoadExceededException;
                MaximumItemsToCompareExceededException; MultipleConflictResolutionEntriesException;
                NameLengthExceededException; PathRequiredException; ReplacementContentRequiredException;
                ReplacementTypeRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                TipsDivergenceExceededException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.merge_branches_by_three_way(x_amz_target, request_options=request_options)
        )

    def merge_pull_request_by_fast_forward(
        self,
        x_amz_target: XAmzTargetMergePullRequestByFastForwardOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attempts to merge the source commit of a pull request into the specified destination branch for that pull
        request at the specified commit using the fast-forward merge strategy. If the merge is successful, it closes the
        pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentReferenceUpdateException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitIdException; InvalidPullRequestIdException; InvalidRepositoryNameException;
                ManualMergeRequiredException; PullRequestAlreadyClosedException;
                PullRequestApprovalRulesNotSatisfiedException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; ReferenceDoesNotExistException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; RepositoryNotAssociatedWithPullRequestException;
                TipOfSourceReferenceIsDifferentException EncryptionIntegrityChecksFailedException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.merge_pull_request_by_fast_forward(x_amz_target, request_options=request_options)
        )

    def merge_pull_request_by_squash(
        self,
        x_amz_target: XAmzTargetMergePullRequestBySquashOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attempts to merge the source commit of a pull request into the specified destination branch for that pull
        request at the specified commit using the squash merge strategy. If the merge is successful, it closes the pull
        request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitMessageLengthExceededException; ConcurrentReferenceUpdateException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; FileContentSizeLimitExceededException;
                FolderContentSizeLimitExceededException; InvalidCommitIdException; InvalidConflictDetailLevelException;
                InvalidConflictResolutionException; InvalidConflictResolutionStrategyException; InvalidEmailException;
                InvalidFileModeException; InvalidPathException; InvalidPullRequestIdException;
                InvalidReplacementContentException; InvalidReplacementTypeException; InvalidRepositoryNameException;
                ManualMergeRequiredException; MaximumConflictResolutionEntriesExceededException;
                MaximumFileContentToLoadExceededException; MaximumItemsToCompareExceededException;
                MultipleConflictResolutionEntriesException; NameLengthExceededException; PathRequiredException;
                PullRequestAlreadyClosedException; PullRequestApprovalRulesNotSatisfiedException;
                PullRequestDoesNotExistException; PullRequestIdRequiredException; ReplacementContentRequiredException;
                ReplacementTypeRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                RepositoryNotAssociatedWithPullRequestException; TipOfSourceReferenceIsDifferentException;
                TipsDivergenceExceededException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.merge_pull_request_by_squash(x_amz_target, request_options=request_options)
        )

    def merge_pull_request_by_three_way(
        self,
        x_amz_target: XAmzTargetMergePullRequestByThreeWayOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attempts to merge the source commit of a pull request into the specified destination branch for that pull
        request at the specified commit using the three-way merge strategy. If the merge is successful, it closes the
        pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitMessageLengthExceededException; ConcurrentReferenceUpdateException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; FileContentSizeLimitExceededException;
                FolderContentSizeLimitExceededException; InvalidCommitIdException; InvalidConflictDetailLevelException;
                InvalidConflictResolutionException; InvalidConflictResolutionStrategyException; InvalidEmailException;
                InvalidFileModeException; InvalidPathException; InvalidPullRequestIdException;
                InvalidReplacementContentException; InvalidReplacementTypeException; InvalidRepositoryNameException;
                ManualMergeRequiredException; MaximumConflictResolutionEntriesExceededException;
                MaximumFileContentToLoadExceededException; MaximumItemsToCompareExceededException;
                MultipleConflictResolutionEntriesException; NameLengthExceededException; PathRequiredException;
                PullRequestAlreadyClosedException; PullRequestApprovalRulesNotSatisfiedException;
                PullRequestDoesNotExistException; PullRequestIdRequiredException; ReplacementContentRequiredException;
                ReplacementTypeRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                RepositoryNotAssociatedWithPullRequestException; TipOfSourceReferenceIsDifferentException;
                TipsDivergenceExceededException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.merge_pull_request_by_three_way(x_amz_target, request_options=request_options)
        )

    def override_pull_request_approval_rules(
        self,
        x_amz_target: XAmzTargetOverridePullRequestApprovalRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets aside (overrides) all approval rule requirements for a specified pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidOverrideStatusException; InvalidPullRequestIdException; InvalidRevisionIdException;
                OverrideAlreadySetException; OverrideStatusRequiredException; PullRequestAlreadyClosedException;
                PullRequestDoesNotExistException; PullRequestIdRequiredException; RevisionIdRequiredException;
                RevisionNotCurrentException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.override_pull_request_approval_rules(x_amz_target, request_options=request_options)
        )

    def post_comment_for_compared_commit(
        self,
        x_amz_target: XAmzTargetPostCommentForComparedCommitOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Posts a comment on the comparison between two commits.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BeforeCommitIdAndAfterCommitIdAreSameException; ClientRequestTokenRequiredException;
                CommentContentRequiredException; CommentContentSizeLimitExceededException; CommitDoesNotExistException;
                CommitIdRequiredException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                IdempotencyParameterMismatchException; InvalidClientRequestTokenException; InvalidCommitIdException;
                InvalidFileLocationException; InvalidFilePositionException; InvalidPathException;
                InvalidRelativeFileVersionEnumException; InvalidRepositoryNameException; PathDoesNotExistException;
                PathRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.post_comment_for_compared_commit(x_amz_target, request_options=request_options)
        )

    def post_comment_for_pull_request(
        self,
        x_amz_target: XAmzTargetPostCommentForPullRequestOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Posts a comment on a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BeforeCommitIdAndAfterCommitIdAreSameException; ClientRequestTokenRequiredException;
                CommentContentRequiredException; CommentContentSizeLimitExceededException; CommitDoesNotExistException;
                CommitIdRequiredException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                IdempotencyParameterMismatchException; InvalidClientRequestTokenException; InvalidCommitIdException;
                InvalidFileLocationException; InvalidFilePositionException; InvalidPathException;
                InvalidPullRequestIdException; InvalidRelativeFileVersionEnumException; InvalidRepositoryNameException;
                PathDoesNotExistException; PathRequiredException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                RepositoryNotAssociatedWithPullRequestException EncryptionIntegrityChecksFailedException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.post_comment_for_pull_request(x_amz_target, request_options=request_options)
        )

    def post_comment_reply(
        self, x_amz_target: XAmzTargetPostCommentReplyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Posts a comment in reply to an existing comment on a comparison between commits or a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientRequestTokenRequiredException; CommentContentRequiredException;
                CommentContentSizeLimitExceededException; CommentDoesNotExistException; CommentIdRequiredException;
                IdempotencyParameterMismatchException; InvalidClientRequestTokenException; InvalidCommentIdException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.post_comment_reply(x_amz_target, request_options=request_options))

    def put_comment_reaction(
        self, x_amz_target: XAmzTargetPutCommentReactionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds or updates a reaction to a specified comment for the user whose identity is used to make the request.
        You can only add or update a reaction for yourself. You cannot add, modify, or delete a reaction for another
        user.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommentDeletedException; CommentDoesNotExistException; CommentIdRequiredException;
                InvalidCommentIdException; InvalidReactionValueException; ReactionLimitExceededException;
                ReactionValueRequiredException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_comment_reaction(x_amz_target, request_options=request_options))

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds or updates tags for a resource in CodeCommit. For a list of valid resources in CodeCommit, see
        CodeCommit Resources and Operations in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRepositoryNameException; InvalidResourceArnException; InvalidSystemTagUsageException;
                InvalidTagsMapException; RepositoryDoesNotExistException; ResourceArnRequiredException;
                TagPolicyException; TagsMapRequiredException; TooManyTagsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags for a resource in CodeCommit. For a list of valid resources in CodeCommit, see CodeCommit
        Resources and Operations in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRepositoryNameException; InvalidResourceArnException; InvalidSystemTagUsageException;
                InvalidTagKeysListException; RepositoryDoesNotExistException; ResourceArnRequiredException;
                TagKeysListRequiredException; TagPolicyException; TooManyTagsException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_approval_rule_template_content(
        self,
        x_amz_target: XAmzTargetUpdateApprovalRuleTemplateContentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the content of an approval rule template. You can change the number of required approvals, the
        membership of the approval rule, and whether an approval pool is defined.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateContentRequiredException; ApprovalRuleTemplateDoesNotExistException;
                ApprovalRuleTemplateNameRequiredException; InvalidApprovalRuleTemplateContentException;
                InvalidApprovalRuleTemplateNameException; InvalidRuleContentSha256Exception ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.update_approval_rule_template_content(x_amz_target, request_options=request_options)
        )

    def update_approval_rule_template_description(
        self,
        x_amz_target: XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the description for a specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateDoesNotExistException; ApprovalRuleTemplateNameRequiredException;
                InvalidApprovalRuleTemplateDescriptionException; InvalidApprovalRuleTemplateNameException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.update_approval_rule_template_description(
                x_amz_target, request_options=request_options
            ),
        )

    def update_approval_rule_template_name(
        self,
        x_amz_target: XAmzTargetUpdateApprovalRuleTemplateNameOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the name of a specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateDoesNotExistException; ApprovalRuleTemplateNameAlreadyExistsException;
                ApprovalRuleTemplateNameRequiredException; InvalidApprovalRuleTemplateNameException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.update_approval_rule_template_name(x_amz_target, request_options=request_options)
        )

    def update_default_branch(
        self, x_amz_target: XAmzTargetUpdateDefaultBranchOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Sets or changes the default branch name for the specified repository. If you use this operation to change the
        default branch name to the current default branch name, a success message is returned even though the default
        branch did not change.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchDoesNotExistException; BranchNameRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidBranchNameException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_default_branch(x_amz_target, request_options=request_options))

    def update_pull_request_approval_rule_content(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestApprovalRuleContentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the structure of an approval rule created specifically for a pull request. For example, you can
        change the number of required approvers and the approval pool for approvers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleContentRequiredException; ApprovalRuleDoesNotExistException;
                ApprovalRuleNameRequiredException; CannotModifyApprovalRuleFromTemplateException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidApprovalRuleContentException;
                InvalidApprovalRuleNameException; InvalidPullRequestIdException; InvalidRuleContentSha256Exception;
                PullRequestAlreadyClosedException; PullRequestDoesNotExistException; PullRequestIdRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_pull_request_approval_rule_content(
                x_amz_target, request_options=request_options
            ),
        )

    def update_pull_request_approval_state(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestApprovalStateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the state of a user's approval on a pull request. The user is derived from the signed-in account when
        the request is made.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalStateRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidApprovalStateException; InvalidPullRequestIdException; InvalidRevisionIdException;
                MaximumNumberOfApprovalsExceededException; PullRequestAlreadyClosedException;
                PullRequestCannotBeApprovedByAuthorException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; RevisionIdRequiredException; RevisionNotCurrentException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_pull_request_approval_state(x_amz_target, request_options=request_options)
        )

    def update_pull_request_description(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestDescriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the contents of the description of a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidDescriptionException; InvalidPullRequestIdException; PullRequestAlreadyClosedException;
                PullRequestDoesNotExistException; PullRequestIdRequiredException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_pull_request_description(x_amz_target, request_options=request_options)
        )

    def update_pull_request_status(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the status of a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidPullRequestIdException; InvalidPullRequestStatusException;
                InvalidPullRequestStatusUpdateException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; PullRequestStatusRequiredException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_pull_request_status(x_amz_target, request_options=request_options))

    def update_pull_request_title(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestTitleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the title of a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPullRequestIdException; InvalidTitleException; PullRequestAlreadyClosedException;
                PullRequestDoesNotExistException; PullRequestIdRequiredException; TitleRequiredException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.update_pull_request_title(x_amz_target, request_options=request_options))

    def update_repository_description(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryDescriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Sets or changes the comment or description for a repository. The description field for a repository accepts
        all HTML characters and all valid Unicode characters. Applications that do not HTML-encode the description and
        display it in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the
        description field in any application that uses this API to display the repository description on a webpage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryDescriptionException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_repository_description(x_amz_target, request_options=request_options)
        )

    def update_repository_encryption_key(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryEncryptionKeyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the Key Management Service encryption key used to encrypt and decrypt a CodeCommit repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyInvalidIdException; EncryptionKeyInvalidUsageException;
                EncryptionKeyNotFoundException; EncryptionKeyRequiredException; EncryptionKeyUnavailableException;
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.update_repository_encryption_key(x_amz_target, request_options=request_options)
        )

    def update_repository_name(
        self, x_amz_target: XAmzTargetUpdateRepositoryNameOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Renames a repository. The repository name must be unique across the calling Amazon Web Services account.
        Repository names are limited to 100 alphanumeric, dash, and underscore characters, and cannot include certain
        characters. The suffix .git is prohibited. For more information about the limits on repository names, see Quotas
        in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameExistsException;
                RepositoryNameRequiredException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_repository_name(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def create_pull_request_approval_rule(
        self,
        x_amz_target: XAmzTargetCreatePullRequestApprovalRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an approval rule for a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleContentRequiredException; ApprovalRuleNameAlreadyExistsException;
                ApprovalRuleNameRequiredException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException; InvalidApprovalRuleContentException;
                InvalidApprovalRuleNameException; InvalidPullRequestIdException; NumberOfRulesExceededException;
                PullRequestAlreadyClosedException; PullRequestDoesNotExistException; PullRequestIdRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_pull_request_approval_rule(
                x_amz_target, request_options=request_options
            ),
        )

    async def create_unreferenced_merge_commit(
        self,
        x_amz_target: XAmzTargetCreateUnreferencedMergeCommitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an unreferenced commit that represents the result of merging two branches using a specified merge
        strategy. This can help you determine the outcome of a potential merge. This API cannot be used with the
        fast-forward merge strategy because that strategy does not create a merge commit. This unreferenced merge commit
        can only be accessed using the GetCommit API or through git commands such as git fetch. To retrieve this commit,
        you must specify its commit ID or otherwise reference it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitMessageLengthExceededException; CommitRequiredException;
                ConcurrentReferenceUpdateException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileContentSizeLimitExceededException; FileModeRequiredException;
                FolderContentSizeLimitExceededException; InvalidCommitException; InvalidConflictDetailLevelException;
                InvalidConflictResolutionException; InvalidConflictResolutionStrategyException; InvalidEmailException;
                InvalidFileModeException; InvalidMergeOptionException; InvalidPathException;
                InvalidReplacementContentException; InvalidReplacementTypeException; InvalidRepositoryNameException;
                ManualMergeRequiredException; MaximumConflictResolutionEntriesExceededException;
                MaximumFileContentToLoadExceededException; MaximumItemsToCompareExceededException;
                MergeOptionRequiredException; MultipleConflictResolutionEntriesException; NameLengthExceededException;
                PathRequiredException; ReplacementContentRequiredException; ReplacementTypeRequiredException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException; TipsDivergenceExceededException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_unreferenced_merge_commit(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_comment_content(
        self,
        x_amz_target: XAmzTargetDeleteCommentContentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the content of a comment made on a change, file, or commit in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommentDeletedException; CommentDoesNotExistException; CommentIdRequiredException;
                InvalidCommentIdException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_comment_content(x_amz_target, request_options=request_options)
        )

    async def delete_pull_request_approval_rule(
        self,
        x_amz_target: XAmzTargetDeletePullRequestApprovalRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an approval rule from a specified pull request. Approval rules can be deleted from a pull request
        only if the pull request is open, and if the approval rule was created specifically for a pull request and not
        generated from an approval rule template associated with the repository where the pull request was created. You
        cannot delete an approval rule from a merged or closed pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleNameRequiredException; CannotDeleteApprovalRuleFromTemplateException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidApprovalRuleNameException; InvalidPullRequestIdException;
                PullRequestAlreadyClosedException; PullRequestDoesNotExistException; PullRequestIdRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_pull_request_approval_rule(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_pull_request_events(
        self,
        x_amz_target: XAmzTargetDescribePullRequestEventsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about one or more pull request events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ActorDoesNotExistException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException; InvalidActorArnException;
                InvalidContinuationTokenException; InvalidMaxResultsException; InvalidPullRequestEventTypeException;
                InvalidPullRequestIdException; PullRequestDoesNotExistException; PullRequestIdRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_pull_request_events(x_amz_target, request_options=request_options)
        )

    async def evaluate_pull_request_approval_rules(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Evaluates whether a pull request has met all the conditions specified in its associated approval rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidPullRequestIdException; InvalidRevisionIdException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; RevisionIdRequiredException; RevisionNotCurrentException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.evaluate_pull_request_approval_rules(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_blob(
        self, x_amz_target: XAmzTargetGetBlobOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the base-64 encoded content of an individual blob in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BlobIdDoesNotExistException; BlobIdRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileTooLargeException; InvalidBlobIdException; InvalidRepositoryNameException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_blob(x_amz_target, request_options=request_options))

    async def get_blob_differences(
        self,
        x_amz_target: XAmzTargetGetBlobDifferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns a structured, line-level diff between two blob versions in a repository. The diff is returned as an
        ordered list of hunks, where each hunk represents a contiguous run of changed lines together with any
        surrounding unchanged context lines. Results are paginated. Use MaxResults and NextToken to retrieve additional
        pages. For the typical usage workflow, see GetDifferences.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BlobIdDoesNotExistException; BlobIdRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileTooLargeException; InvalidBlobIdException; InvalidContinuationTokenException;
                InvalidMaxResultsException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; ValidationException EncryptionIntegrityChecksFailedException ``error``
                is ``RawError``."""
        return unwrap(await self._with_raw_response.get_blob_differences(x_amz_target, request_options=request_options))

    async def get_comment_reactions(
        self,
        x_amz_target: XAmzTargetGetCommentReactionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about reactions to a specified comment ID. Reactions from users who have been deleted
        will not be included in the count.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommentDeletedException; CommentDoesNotExistException; CommentIdRequiredException;
                InvalidCommentIdException; InvalidContinuationTokenException; InvalidMaxResultsException;
                InvalidReactionUserArnException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_comment_reactions(x_amz_target, request_options=request_options)
        )

    async def get_differences(
        self, x_amz_target: XAmzTargetGetDifferencesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the differences in a valid commit specifier (such as a branch, tag, HEAD, commit
        ID, or other fully qualified reference). Results can be limited to a specified path. For line-level diff
        details, pass the beforeBlob.blobId and afterBlob.blobId values from a Difference object to GetBlobDifferences.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitException; InvalidCommitIdException; InvalidContinuationTokenException;
                InvalidMaxResultsException; InvalidPathException; InvalidRepositoryNameException;
                PathDoesNotExistException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_differences(x_amz_target, request_options=request_options))

    async def get_folder(
        self, x_amz_target: XAmzTargetGetFolderOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the contents of a specified folder in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException; FolderDoesNotExistException;
                InvalidCommitException; InvalidPathException; InvalidRepositoryNameException; PathRequiredException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_folder(x_amz_target, request_options=request_options))

    async def get_merge_commit(
        self, x_amz_target: XAmzTargetGetMergeCommitOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a specified merge commit.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitException; InvalidConflictDetailLevelException; InvalidConflictResolutionStrategyException;
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_merge_commit(x_amz_target, request_options=request_options))

    async def get_merge_options(
        self, x_amz_target: XAmzTargetGetMergeOptionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about the merge options available for merging two specified branches. For details about
        why a merge option is not available, use GetMergeConflicts or DescribeMergeConflicts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitException; InvalidConflictDetailLevelException; InvalidConflictResolutionStrategyException;
                InvalidRepositoryNameException; MaximumFileContentToLoadExceededException;
                MaximumItemsToCompareExceededException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; TipsDivergenceExceededException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_merge_options(x_amz_target, request_options=request_options))

    async def get_pull_request_approval_states(
        self,
        x_amz_target: XAmzTargetGetPullRequestApprovalStatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about the approval states for a specified pull request. Approval states only apply to pull
        requests that have one or more approval rules applied to them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidPullRequestIdException; InvalidRevisionIdException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; RevisionIdRequiredException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_pull_request_approval_states(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_pull_request_override_state(
        self,
        x_amz_target: XAmzTargetGetPullRequestOverrideStateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about whether approval rules have been set aside (overridden) for a pull request, and if
        so, the Amazon Resource Name (ARN) of the user or identity that overrode the rules and their requirements for
        the pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidPullRequestIdException; InvalidRevisionIdException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; RevisionIdRequiredException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_pull_request_override_state(x_amz_target, request_options=request_options)
        )

    async def list_associated_approval_rule_templates_for_repository(
        self,
        x_amz_target: XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all approval rule templates that are associated with a specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidContinuationTokenException; InvalidMaxResultsException; InvalidRepositoryNameException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_associated_approval_rule_templates_for_repository(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_branches(
        self, x_amz_target: XAmzTargetListBranchesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about one or more branches in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidContinuationTokenException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_branches(x_amz_target, request_options=request_options))

    async def list_file_commit_history(
        self,
        x_amz_target: XAmzTargetListFileCommitHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of commits and changes to a specified file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitException; InvalidContinuationTokenException; InvalidMaxResultsException;
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                TipsDivergenceExceededException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_file_commit_history(x_amz_target, request_options=request_options)
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about Amazon Web Servicestags for a specified Amazon Resource Name (ARN) in CodeCommit. For
        a list of valid resources in CodeCommit, see CodeCommit Resources and Operations in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRepositoryNameException; InvalidResourceArnException; RepositoryDoesNotExistException;
                ResourceArnRequiredException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def merge_branches_by_fast_forward(
        self,
        x_amz_target: XAmzTargetMergeBranchesByFastForwardOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Merges two branches using the fast-forward merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchDoesNotExistException; BranchNameIsTagNameException; BranchNameRequiredException;
                CommitDoesNotExistException; CommitRequiredException; ConcurrentReferenceUpdateException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidBranchNameException; InvalidCommitException;
                InvalidRepositoryNameException; InvalidTargetBranchException; ManualMergeRequiredException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException; TipsDivergenceExceededException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.merge_branches_by_fast_forward(x_amz_target, request_options=request_options)
        )

    async def merge_branches_by_squash(
        self,
        x_amz_target: XAmzTargetMergeBranchesBySquashOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Merges two branches using the squash merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchDoesNotExistException; BranchNameIsTagNameException; BranchNameRequiredException;
                CommitDoesNotExistException; CommitMessageLengthExceededException; CommitRequiredException;
                ConcurrentReferenceUpdateException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileContentSizeLimitExceededException; FileModeRequiredException;
                FolderContentSizeLimitExceededException; InvalidBranchNameException; InvalidCommitException;
                InvalidConflictDetailLevelException; InvalidConflictResolutionException;
                InvalidConflictResolutionStrategyException; InvalidEmailException; InvalidFileModeException;
                InvalidPathException; InvalidReplacementContentException; InvalidReplacementTypeException;
                InvalidRepositoryNameException; InvalidTargetBranchException; ManualMergeRequiredException;
                MaximumConflictResolutionEntriesExceededException; MaximumFileContentToLoadExceededException;
                MaximumItemsToCompareExceededException; MultipleConflictResolutionEntriesException;
                NameLengthExceededException; PathRequiredException; ReplacementContentRequiredException;
                ReplacementTypeRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                TipsDivergenceExceededException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.merge_branches_by_squash(x_amz_target, request_options=request_options)
        )

    async def merge_branches_by_three_way(
        self,
        x_amz_target: XAmzTargetMergeBranchesByThreeWayOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Merges two specified branches using the three-way merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchDoesNotExistException; BranchNameIsTagNameException; BranchNameRequiredException;
                CommitDoesNotExistException; CommitMessageLengthExceededException; CommitRequiredException;
                ConcurrentReferenceUpdateException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileContentSizeLimitExceededException; FileModeRequiredException;
                FolderContentSizeLimitExceededException; InvalidBranchNameException; InvalidCommitException;
                InvalidConflictDetailLevelException; InvalidConflictResolutionException;
                InvalidConflictResolutionStrategyException; InvalidEmailException; InvalidFileModeException;
                InvalidPathException; InvalidReplacementContentException; InvalidReplacementTypeException;
                InvalidRepositoryNameException; InvalidTargetBranchException; ManualMergeRequiredException;
                MaximumConflictResolutionEntriesExceededException; MaximumFileContentToLoadExceededException;
                MaximumItemsToCompareExceededException; MultipleConflictResolutionEntriesException;
                NameLengthExceededException; PathRequiredException; ReplacementContentRequiredException;
                ReplacementTypeRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                TipsDivergenceExceededException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.merge_branches_by_three_way(x_amz_target, request_options=request_options)
        )

    async def merge_pull_request_by_fast_forward(
        self,
        x_amz_target: XAmzTargetMergePullRequestByFastForwardOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attempts to merge the source commit of a pull request into the specified destination branch for that pull
        request at the specified commit using the fast-forward merge strategy. If the merge is successful, it closes the
        pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConcurrentReferenceUpdateException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitIdException; InvalidPullRequestIdException; InvalidRepositoryNameException;
                ManualMergeRequiredException; PullRequestAlreadyClosedException;
                PullRequestApprovalRulesNotSatisfiedException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; ReferenceDoesNotExistException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; RepositoryNotAssociatedWithPullRequestException;
                TipOfSourceReferenceIsDifferentException EncryptionIntegrityChecksFailedException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.merge_pull_request_by_fast_forward(
                x_amz_target, request_options=request_options
            ),
        )

    async def merge_pull_request_by_squash(
        self,
        x_amz_target: XAmzTargetMergePullRequestBySquashOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attempts to merge the source commit of a pull request into the specified destination branch for that pull
        request at the specified commit using the squash merge strategy. If the merge is successful, it closes the pull
        request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitMessageLengthExceededException; ConcurrentReferenceUpdateException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; FileContentSizeLimitExceededException;
                FolderContentSizeLimitExceededException; InvalidCommitIdException; InvalidConflictDetailLevelException;
                InvalidConflictResolutionException; InvalidConflictResolutionStrategyException; InvalidEmailException;
                InvalidFileModeException; InvalidPathException; InvalidPullRequestIdException;
                InvalidReplacementContentException; InvalidReplacementTypeException; InvalidRepositoryNameException;
                ManualMergeRequiredException; MaximumConflictResolutionEntriesExceededException;
                MaximumFileContentToLoadExceededException; MaximumItemsToCompareExceededException;
                MultipleConflictResolutionEntriesException; NameLengthExceededException; PathRequiredException;
                PullRequestAlreadyClosedException; PullRequestApprovalRulesNotSatisfiedException;
                PullRequestDoesNotExistException; PullRequestIdRequiredException; ReplacementContentRequiredException;
                ReplacementTypeRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                RepositoryNotAssociatedWithPullRequestException; TipOfSourceReferenceIsDifferentException;
                TipsDivergenceExceededException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.merge_pull_request_by_squash(x_amz_target, request_options=request_options)
        )

    async def merge_pull_request_by_three_way(
        self,
        x_amz_target: XAmzTargetMergePullRequestByThreeWayOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attempts to merge the source commit of a pull request into the specified destination branch for that pull
        request at the specified commit using the three-way merge strategy. If the merge is successful, it closes the
        pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitMessageLengthExceededException; ConcurrentReferenceUpdateException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; FileContentSizeLimitExceededException;
                FolderContentSizeLimitExceededException; InvalidCommitIdException; InvalidConflictDetailLevelException;
                InvalidConflictResolutionException; InvalidConflictResolutionStrategyException; InvalidEmailException;
                InvalidFileModeException; InvalidPathException; InvalidPullRequestIdException;
                InvalidReplacementContentException; InvalidReplacementTypeException; InvalidRepositoryNameException;
                ManualMergeRequiredException; MaximumConflictResolutionEntriesExceededException;
                MaximumFileContentToLoadExceededException; MaximumItemsToCompareExceededException;
                MultipleConflictResolutionEntriesException; NameLengthExceededException; PathRequiredException;
                PullRequestAlreadyClosedException; PullRequestApprovalRulesNotSatisfiedException;
                PullRequestDoesNotExistException; PullRequestIdRequiredException; ReplacementContentRequiredException;
                ReplacementTypeRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                RepositoryNotAssociatedWithPullRequestException; TipOfSourceReferenceIsDifferentException;
                TipsDivergenceExceededException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.merge_pull_request_by_three_way(x_amz_target, request_options=request_options)
        )

    async def override_pull_request_approval_rules(
        self,
        x_amz_target: XAmzTargetOverridePullRequestApprovalRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets aside (overrides) all approval rule requirements for a specified pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidOverrideStatusException; InvalidPullRequestIdException; InvalidRevisionIdException;
                OverrideAlreadySetException; OverrideStatusRequiredException; PullRequestAlreadyClosedException;
                PullRequestDoesNotExistException; PullRequestIdRequiredException; RevisionIdRequiredException;
                RevisionNotCurrentException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.override_pull_request_approval_rules(
                x_amz_target, request_options=request_options
            ),
        )

    async def post_comment_for_compared_commit(
        self,
        x_amz_target: XAmzTargetPostCommentForComparedCommitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Posts a comment on the comparison between two commits.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BeforeCommitIdAndAfterCommitIdAreSameException; ClientRequestTokenRequiredException;
                CommentContentRequiredException; CommentContentSizeLimitExceededException; CommitDoesNotExistException;
                CommitIdRequiredException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                IdempotencyParameterMismatchException; InvalidClientRequestTokenException; InvalidCommitIdException;
                InvalidFileLocationException; InvalidFilePositionException; InvalidPathException;
                InvalidRelativeFileVersionEnumException; InvalidRepositoryNameException; PathDoesNotExistException;
                PathRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.post_comment_for_compared_commit(
                x_amz_target, request_options=request_options
            ),
        )

    async def post_comment_for_pull_request(
        self,
        x_amz_target: XAmzTargetPostCommentForPullRequestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Posts a comment on a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BeforeCommitIdAndAfterCommitIdAreSameException; ClientRequestTokenRequiredException;
                CommentContentRequiredException; CommentContentSizeLimitExceededException; CommitDoesNotExistException;
                CommitIdRequiredException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                IdempotencyParameterMismatchException; InvalidClientRequestTokenException; InvalidCommitIdException;
                InvalidFileLocationException; InvalidFilePositionException; InvalidPathException;
                InvalidPullRequestIdException; InvalidRelativeFileVersionEnumException; InvalidRepositoryNameException;
                PathDoesNotExistException; PathRequiredException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                RepositoryNotAssociatedWithPullRequestException EncryptionIntegrityChecksFailedException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.post_comment_for_pull_request(x_amz_target, request_options=request_options)
        )

    async def post_comment_reply(
        self, x_amz_target: XAmzTargetPostCommentReplyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Posts a comment in reply to an existing comment on a comparison between commits or a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientRequestTokenRequiredException; CommentContentRequiredException;
                CommentContentSizeLimitExceededException; CommentDoesNotExistException; CommentIdRequiredException;
                IdempotencyParameterMismatchException; InvalidClientRequestTokenException; InvalidCommentIdException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.post_comment_reply(x_amz_target, request_options=request_options))

    async def put_comment_reaction(
        self,
        x_amz_target: XAmzTargetPutCommentReactionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates a reaction to a specified comment for the user whose identity is used to make the request.
        You can only add or update a reaction for yourself. You cannot add, modify, or delete a reaction for another
        user.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommentDeletedException; CommentDoesNotExistException; CommentIdRequiredException;
                InvalidCommentIdException; InvalidReactionValueException; ReactionLimitExceededException;
                ReactionValueRequiredException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_comment_reaction(x_amz_target, request_options=request_options))

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds or updates tags for a resource in CodeCommit. For a list of valid resources in CodeCommit, see
        CodeCommit Resources and Operations in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRepositoryNameException; InvalidResourceArnException; InvalidSystemTagUsageException;
                InvalidTagsMapException; RepositoryDoesNotExistException; ResourceArnRequiredException;
                TagPolicyException; TagsMapRequiredException; TooManyTagsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags for a resource in CodeCommit. For a list of valid resources in CodeCommit, see CodeCommit
        Resources and Operations in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRepositoryNameException; InvalidResourceArnException; InvalidSystemTagUsageException;
                InvalidTagKeysListException; RepositoryDoesNotExistException; ResourceArnRequiredException;
                TagKeysListRequiredException; TagPolicyException; TooManyTagsException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_approval_rule_template_content(
        self,
        x_amz_target: XAmzTargetUpdateApprovalRuleTemplateContentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the content of an approval rule template. You can change the number of required approvals, the
        membership of the approval rule, and whether an approval pool is defined.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateContentRequiredException; ApprovalRuleTemplateDoesNotExistException;
                ApprovalRuleTemplateNameRequiredException; InvalidApprovalRuleTemplateContentException;
                InvalidApprovalRuleTemplateNameException; InvalidRuleContentSha256Exception ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_approval_rule_template_content(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_approval_rule_template_description(
        self,
        x_amz_target: XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the description for a specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateDoesNotExistException; ApprovalRuleTemplateNameRequiredException;
                InvalidApprovalRuleTemplateDescriptionException; InvalidApprovalRuleTemplateNameException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_approval_rule_template_description(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_approval_rule_template_name(
        self,
        x_amz_target: XAmzTargetUpdateApprovalRuleTemplateNameOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the name of a specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateDoesNotExistException; ApprovalRuleTemplateNameAlreadyExistsException;
                ApprovalRuleTemplateNameRequiredException; InvalidApprovalRuleTemplateNameException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_approval_rule_template_name(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_default_branch(
        self,
        x_amz_target: XAmzTargetUpdateDefaultBranchOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets or changes the default branch name for the specified repository. If you use this operation to change the
        default branch name to the current default branch name, a success message is returned even though the default
        branch did not change.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchDoesNotExistException; BranchNameRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidBranchNameException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_default_branch(x_amz_target, request_options=request_options)
        )

    async def update_pull_request_approval_rule_content(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestApprovalRuleContentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the structure of an approval rule created specifically for a pull request. For example, you can
        change the number of required approvers and the approval pool for approvers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleContentRequiredException; ApprovalRuleDoesNotExistException;
                ApprovalRuleNameRequiredException; CannotModifyApprovalRuleFromTemplateException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidApprovalRuleContentException;
                InvalidApprovalRuleNameException; InvalidPullRequestIdException; InvalidRuleContentSha256Exception;
                PullRequestAlreadyClosedException; PullRequestDoesNotExistException; PullRequestIdRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_pull_request_approval_rule_content(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_pull_request_approval_state(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestApprovalStateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the state of a user's approval on a pull request. The user is derived from the signed-in account when
        the request is made.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalStateRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidApprovalStateException; InvalidPullRequestIdException; InvalidRevisionIdException;
                MaximumNumberOfApprovalsExceededException; PullRequestAlreadyClosedException;
                PullRequestCannotBeApprovedByAuthorException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; RevisionIdRequiredException; RevisionNotCurrentException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_pull_request_approval_state(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_pull_request_description(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestDescriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the contents of the description of a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidDescriptionException; InvalidPullRequestIdException; PullRequestAlreadyClosedException;
                PullRequestDoesNotExistException; PullRequestIdRequiredException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_pull_request_description(x_amz_target, request_options=request_options)
        )

    async def update_pull_request_status(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the status of a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidPullRequestIdException; InvalidPullRequestStatusException;
                InvalidPullRequestStatusUpdateException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; PullRequestStatusRequiredException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_pull_request_status(x_amz_target, request_options=request_options)
        )

    async def update_pull_request_title(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestTitleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces the title of a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidPullRequestIdException; InvalidTitleException; PullRequestAlreadyClosedException;
                PullRequestDoesNotExistException; PullRequestIdRequiredException; TitleRequiredException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_pull_request_title(x_amz_target, request_options=request_options)
        )

    async def update_repository_description(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryDescriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Sets or changes the comment or description for a repository. The description field for a repository accepts
        all HTML characters and all valid Unicode characters. Applications that do not HTML-encode the description and
        display it in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the
        description field in any application that uses this API to display the repository description on a webpage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryDescriptionException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_repository_description(x_amz_target, request_options=request_options)
        )

    async def update_repository_encryption_key(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryEncryptionKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the Key Management Service encryption key used to encrypt and decrypt a CodeCommit repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyInvalidIdException; EncryptionKeyInvalidUsageException;
                EncryptionKeyNotFoundException; EncryptionKeyRequiredException; EncryptionKeyUnavailableException;
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_repository_encryption_key(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_repository_name(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryNameOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Renames a repository. The repository name must be unique across the calling Amazon Web Services account.
        Repository names are limited to 100 alphanumeric, dash, and underscore characters, and cannot include certain
        characters. The suffix .git is prohibited. For more information about the limits on repository names, see Quotas
        in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameExistsException;
                RepositoryNameRequiredException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_repository_name(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_pull_request_approval_rule(
        self,
        x_amz_target: XAmzTargetCreatePullRequestApprovalRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePullRequestApprovalRuleErrorBody]:
        """Creates an approval rule for a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePullRequestApprovalRule"),
            headers=[
                param[XAmzTargetCreatePullRequestApprovalRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_pull_request_approval_rule_error_mapper,
            request_options=request_options,
        )

    def create_unreferenced_merge_commit(
        self,
        x_amz_target: XAmzTargetCreateUnreferencedMergeCommitOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUnreferencedMergeCommitErrorBody]:
        """Creates an unreferenced commit that represents the result of merging two branches using a specified merge
        strategy. This can help you determine the outcome of a potential merge. This API cannot be used with the
        fast-forward merge strategy because that strategy does not create a merge commit. This unreferenced merge commit
        can only be accessed using the GetCommit API or through git commands such as git fetch. To retrieve this commit,
        you must specify its commit ID or otherwise reference it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateUnreferencedMergeCommit"),
            headers=[
                param[XAmzTargetCreateUnreferencedMergeCommitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_unreferenced_merge_commit_error_mapper,
            request_options=request_options,
        )

    def delete_comment_content(
        self, x_amz_target: XAmzTargetDeleteCommentContentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteCommentContentErrorBody]:
        """Deletes the content of a comment made on a change, file, or commit in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCommentContent"),
            headers=[
                param[XAmzTargetDeleteCommentContentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_comment_content_error_mapper,
            request_options=request_options,
        )

    def delete_pull_request_approval_rule(
        self,
        x_amz_target: XAmzTargetDeletePullRequestApprovalRuleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePullRequestApprovalRuleErrorBody]:
        """Deletes an approval rule from a specified pull request. Approval rules can be deleted from a pull request
        only if the pull request is open, and if the approval rule was created specifically for a pull request and not
        generated from an approval rule template associated with the repository where the pull request was created. You
        cannot delete an approval rule from a merged or closed pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePullRequestApprovalRule"),
            headers=[
                param[XAmzTargetDeletePullRequestApprovalRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_pull_request_approval_rule_error_mapper,
            request_options=request_options,
        )

    def describe_pull_request_events(
        self,
        x_amz_target: XAmzTargetDescribePullRequestEventsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePullRequestEventsErrorBody]:
        """Returns information about one or more pull request events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePullRequestEvents"),
            headers=[
                param[XAmzTargetDescribePullRequestEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_pull_request_events_error_mapper,
            request_options=request_options,
        )

    def evaluate_pull_request_approval_rules(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EvaluatePullRequestApprovalRulesErrorBody]:
        """Evaluates whether a pull request has met all the conditions specified in its associated approval rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EvaluatePullRequestApprovalRules"),
            headers=[
                param[XAmzTargetAwsCodeCommitOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=evaluate_pull_request_approval_rules_error_mapper,
            request_options=request_options,
        )

    def get_blob(
        self, x_amz_target: XAmzTargetGetBlobOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBlobErrorBody]:
        """Returns the base-64 encoded content of an individual blob in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBlob"),
            headers=[
                param[XAmzTargetGetBlobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_blob_error_mapper,
            request_options=request_options,
        )

    def get_blob_differences(
        self, x_amz_target: XAmzTargetGetBlobDifferencesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBlobDifferencesErrorBody]:
        """Returns a structured, line-level diff between two blob versions in a repository. The diff is returned as an
        ordered list of hunks, where each hunk represents a contiguous run of changed lines together with any
        surrounding unchanged context lines. Results are paginated. Use MaxResults and NextToken to retrieve additional
        pages. For the typical usage workflow, see GetDifferences.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBlobDifferences"),
            headers=[
                param[XAmzTargetGetBlobDifferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_blob_differences_error_mapper,
            request_options=request_options,
        )

    def get_comment_reactions(
        self, x_amz_target: XAmzTargetGetCommentReactionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCommentReactionsErrorBody]:
        """Returns information about reactions to a specified comment ID. Reactions from users who have been deleted
        will not be included in the count.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCommentReactions"),
            headers=[
                param[XAmzTargetGetCommentReactionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_comment_reactions_error_mapper,
            request_options=request_options,
        )

    def get_differences(
        self, x_amz_target: XAmzTargetGetDifferencesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDifferencesErrorBody]:
        """Returns information about the differences in a valid commit specifier (such as a branch, tag, HEAD, commit
        ID, or other fully qualified reference). Results can be limited to a specified path. For line-level diff
        details, pass the beforeBlob.blobId and afterBlob.blobId values from a Difference object to GetBlobDifferences.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDifferences"),
            headers=[
                param[XAmzTargetGetDifferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_differences_error_mapper,
            request_options=request_options,
        )

    def get_folder(
        self, x_amz_target: XAmzTargetGetFolderOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetFolderErrorBody]:
        """Returns the contents of a specified folder in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetFolder"),
            headers=[
                param[XAmzTargetGetFolderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_folder_error_mapper,
            request_options=request_options,
        )

    def get_merge_commit(
        self, x_amz_target: XAmzTargetGetMergeCommitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMergeCommitErrorBody]:
        """Returns information about a specified merge commit.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetMergeCommit"),
            headers=[
                param[XAmzTargetGetMergeCommitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_merge_commit_error_mapper,
            request_options=request_options,
        )

    def get_merge_options(
        self, x_amz_target: XAmzTargetGetMergeOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMergeOptionsErrorBody]:
        """Returns information about the merge options available for merging two specified branches. For details about
        why a merge option is not available, use GetMergeConflicts or DescribeMergeConflicts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetMergeOptions"),
            headers=[
                param[XAmzTargetGetMergeOptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_merge_options_error_mapper,
            request_options=request_options,
        )

    def get_pull_request_approval_states(
        self,
        x_amz_target: XAmzTargetGetPullRequestApprovalStatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPullRequestApprovalStatesErrorBody]:
        """Gets information about the approval states for a specified pull request. Approval states only apply to pull
        requests that have one or more approval rules applied to them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPullRequestApprovalStates"),
            headers=[
                param[XAmzTargetGetPullRequestApprovalStatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_pull_request_approval_states_error_mapper,
            request_options=request_options,
        )

    def get_pull_request_override_state(
        self,
        x_amz_target: XAmzTargetGetPullRequestOverrideStateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPullRequestOverrideStateErrorBody]:
        """Returns information about whether approval rules have been set aside (overridden) for a pull request, and if
        so, the Amazon Resource Name (ARN) of the user or identity that overrode the rules and their requirements for
        the pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPullRequestOverrideState"),
            headers=[
                param[XAmzTargetGetPullRequestOverrideStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_pull_request_override_state_error_mapper,
            request_options=request_options,
        )

    def list_associated_approval_rule_templates_for_repository(
        self,
        x_amz_target: XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAssociatedApprovalRuleTemplatesForRepositoryErrorBody]:
        """Lists all approval rule templates that are associated with a specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAssociatedApprovalRuleTemplatesForRepository"),
            headers=[
                param[XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_associated_approval_rule_templates_for_repository_error_mapper,
            request_options=request_options,
        )

    def list_branches(
        self, x_amz_target: XAmzTargetListBranchesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListBranchesErrorBody]:
        """Gets information about one or more branches in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListBranches"),
            headers=[
                param[XAmzTargetListBranchesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_branches_error_mapper,
            request_options=request_options,
        )

    def list_file_commit_history(
        self, x_amz_target: XAmzTargetListFileCommitHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListFileCommitHistoryErrorBody]:
        """Retrieves a list of commits and changes to a specified file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFileCommitHistory"),
            headers=[
                param[XAmzTargetListFileCommitHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_file_commit_history_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Gets information about Amazon Web Servicestags for a specified Amazon Resource Name (ARN) in CodeCommit. For
        a list of valid resources in CodeCommit, see CodeCommit Resources and Operations in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def merge_branches_by_fast_forward(
        self,
        x_amz_target: XAmzTargetMergeBranchesByFastForwardOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergeBranchesByFastForwardErrorBody]:
        """Merges two branches using the fast-forward merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergeBranchesByFastForward"),
            headers=[
                param[XAmzTargetMergeBranchesByFastForwardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=merge_branches_by_fast_forward_error_mapper,
            request_options=request_options,
        )

    def merge_branches_by_squash(
        self, x_amz_target: XAmzTargetMergeBranchesBySquashOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, MergeBranchesBySquashErrorBody]:
        """Merges two branches using the squash merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergeBranchesBySquash"),
            headers=[
                param[XAmzTargetMergeBranchesBySquashOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=merge_branches_by_squash_error_mapper,
            request_options=request_options,
        )

    def merge_branches_by_three_way(
        self,
        x_amz_target: XAmzTargetMergeBranchesByThreeWayOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergeBranchesByThreeWayErrorBody]:
        """Merges two specified branches using the three-way merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergeBranchesByThreeWay"),
            headers=[
                param[XAmzTargetMergeBranchesByThreeWayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=merge_branches_by_three_way_error_mapper,
            request_options=request_options,
        )

    def merge_pull_request_by_fast_forward(
        self,
        x_amz_target: XAmzTargetMergePullRequestByFastForwardOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergePullRequestByFastForwardErrorBody]:
        """Attempts to merge the source commit of a pull request into the specified destination branch for that pull
        request at the specified commit using the fast-forward merge strategy. If the merge is successful, it closes the
        pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergePullRequestByFastForward"),
            headers=[
                param[XAmzTargetMergePullRequestByFastForwardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=merge_pull_request_by_fast_forward_error_mapper,
            request_options=request_options,
        )

    def merge_pull_request_by_squash(
        self,
        x_amz_target: XAmzTargetMergePullRequestBySquashOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergePullRequestBySquashErrorBody]:
        """Attempts to merge the source commit of a pull request into the specified destination branch for that pull
        request at the specified commit using the squash merge strategy. If the merge is successful, it closes the pull
        request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergePullRequestBySquash"),
            headers=[
                param[XAmzTargetMergePullRequestBySquashOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=merge_pull_request_by_squash_error_mapper,
            request_options=request_options,
        )

    def merge_pull_request_by_three_way(
        self,
        x_amz_target: XAmzTargetMergePullRequestByThreeWayOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergePullRequestByThreeWayErrorBody]:
        """Attempts to merge the source commit of a pull request into the specified destination branch for that pull
        request at the specified commit using the three-way merge strategy. If the merge is successful, it closes the
        pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergePullRequestByThreeWay"),
            headers=[
                param[XAmzTargetMergePullRequestByThreeWayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=merge_pull_request_by_three_way_error_mapper,
            request_options=request_options,
        )

    def override_pull_request_approval_rules(
        self,
        x_amz_target: XAmzTargetOverridePullRequestApprovalRulesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, OverridePullRequestApprovalRulesErrorBody]:
        """Sets aside (overrides) all approval rule requirements for a specified pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#OverridePullRequestApprovalRules"),
            headers=[
                param[XAmzTargetOverridePullRequestApprovalRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=override_pull_request_approval_rules_error_mapper,
            request_options=request_options,
        )

    def post_comment_for_compared_commit(
        self,
        x_amz_target: XAmzTargetPostCommentForComparedCommitOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostCommentForComparedCommitErrorBody]:
        """Posts a comment on the comparison between two commits.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PostCommentForComparedCommit"),
            headers=[
                param[XAmzTargetPostCommentForComparedCommitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=post_comment_for_compared_commit_error_mapper,
            request_options=request_options,
        )

    def post_comment_for_pull_request(
        self,
        x_amz_target: XAmzTargetPostCommentForPullRequestOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostCommentForPullRequestErrorBody]:
        """Posts a comment on a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PostCommentForPullRequest"),
            headers=[
                param[XAmzTargetPostCommentForPullRequestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=post_comment_for_pull_request_error_mapper,
            request_options=request_options,
        )

    def post_comment_reply(
        self, x_amz_target: XAmzTargetPostCommentReplyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PostCommentReplyErrorBody]:
        """Posts a comment in reply to an existing comment on a comparison between commits or a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PostCommentReply"),
            headers=[
                param[XAmzTargetPostCommentReplyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=post_comment_reply_error_mapper,
            request_options=request_options,
        )

    def put_comment_reaction(
        self, x_amz_target: XAmzTargetPutCommentReactionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutCommentReactionErrorBody]:
        """Adds or updates a reaction to a specified comment for the user whose identity is used to make the request.
        You can only add or update a reaction for yourself. You cannot add, modify, or delete a reaction for another
        user.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutCommentReaction"),
            headers=[
                param[XAmzTargetPutCommentReactionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_comment_reaction_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds or updates tags for a resource in CodeCommit. For a list of valid resources in CodeCommit, see
        CodeCommit Resources and Operations in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes tags for a resource in CodeCommit. For a list of valid resources in CodeCommit, see CodeCommit
        Resources and Operations in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_approval_rule_template_content(
        self,
        x_amz_target: XAmzTargetUpdateApprovalRuleTemplateContentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateApprovalRuleTemplateContentErrorBody]:
        """Updates the content of an approval rule template. You can change the number of required approvals, the
        membership of the approval rule, and whether an approval pool is defined.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateApprovalRuleTemplateContent"),
            headers=[
                param[XAmzTargetUpdateApprovalRuleTemplateContentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_approval_rule_template_content_error_mapper,
            request_options=request_options,
        )

    def update_approval_rule_template_description(
        self,
        x_amz_target: XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateApprovalRuleTemplateDescriptionErrorBody]:
        """Updates the description for a specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateApprovalRuleTemplateDescription"),
            headers=[
                param[XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_approval_rule_template_description_error_mapper,
            request_options=request_options,
        )

    def update_approval_rule_template_name(
        self,
        x_amz_target: XAmzTargetUpdateApprovalRuleTemplateNameOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateApprovalRuleTemplateNameErrorBody]:
        """Updates the name of a specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateApprovalRuleTemplateName"),
            headers=[
                param[XAmzTargetUpdateApprovalRuleTemplateNameOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_approval_rule_template_name_error_mapper,
            request_options=request_options,
        )

    def update_default_branch(
        self, x_amz_target: XAmzTargetUpdateDefaultBranchOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateDefaultBranchErrorBody]:
        """Sets or changes the default branch name for the specified repository. If you use this operation to change the
        default branch name to the current default branch name, a success message is returned even though the default
        branch did not change.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDefaultBranch"),
            headers=[
                param[XAmzTargetUpdateDefaultBranchOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_default_branch_error_mapper,
            request_options=request_options,
        )

    def update_pull_request_approval_rule_content(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestApprovalRuleContentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePullRequestApprovalRuleContentErrorBody]:
        """Updates the structure of an approval rule created specifically for a pull request. For example, you can
        change the number of required approvers and the approval pool for approvers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePullRequestApprovalRuleContent"),
            headers=[
                param[XAmzTargetUpdatePullRequestApprovalRuleContentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_pull_request_approval_rule_content_error_mapper,
            request_options=request_options,
        )

    def update_pull_request_approval_state(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestApprovalStateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePullRequestApprovalStateErrorBody]:
        """Updates the state of a user's approval on a pull request. The user is derived from the signed-in account when
        the request is made.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePullRequestApprovalState"),
            headers=[
                param[XAmzTargetUpdatePullRequestApprovalStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_pull_request_approval_state_error_mapper,
            request_options=request_options,
        )

    def update_pull_request_description(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestDescriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePullRequestDescriptionErrorBody]:
        """Replaces the contents of the description of a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePullRequestDescription"),
            headers=[
                param[XAmzTargetUpdatePullRequestDescriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_pull_request_description_error_mapper,
            request_options=request_options,
        )

    def update_pull_request_status(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePullRequestStatusErrorBody]:
        """Updates the status of a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePullRequestStatus"),
            headers=[
                param[XAmzTargetUpdatePullRequestStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_pull_request_status_error_mapper,
            request_options=request_options,
        )

    def update_pull_request_title(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestTitleOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePullRequestTitleErrorBody]:
        """Replaces the title of a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePullRequestTitle"),
            headers=[
                param[XAmzTargetUpdatePullRequestTitleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_pull_request_title_error_mapper,
            request_options=request_options,
        )

    def update_repository_description(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryDescriptionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRepositoryDescriptionErrorBody]:
        """Sets or changes the comment or description for a repository. The description field for a repository accepts
        all HTML characters and all valid Unicode characters. Applications that do not HTML-encode the description and
        display it in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the
        description field in any application that uses this API to display the repository description on a webpage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRepositoryDescription"),
            headers=[
                param[XAmzTargetUpdateRepositoryDescriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_repository_description_error_mapper,
            request_options=request_options,
        )

    def update_repository_encryption_key(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryEncryptionKeyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRepositoryEncryptionKeyErrorBody]:
        """Updates the Key Management Service encryption key used to encrypt and decrypt a CodeCommit repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRepositoryEncryptionKey"),
            headers=[
                param[XAmzTargetUpdateRepositoryEncryptionKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_repository_encryption_key_error_mapper,
            request_options=request_options,
        )

    def update_repository_name(
        self, x_amz_target: XAmzTargetUpdateRepositoryNameOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateRepositoryNameErrorBody]:
        """Renames a repository. The repository name must be unique across the calling Amazon Web Services account.
        Repository names are limited to 100 alphanumeric, dash, and underscore characters, and cannot include certain
        characters. The suffix .git is prohibited. For more information about the limits on repository names, see Quotas
        in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRepositoryName"),
            headers=[
                param[XAmzTargetUpdateRepositoryNameOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_repository_name_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_pull_request_approval_rule(
        self,
        x_amz_target: XAmzTargetCreatePullRequestApprovalRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePullRequestApprovalRuleErrorBody]:
        """Creates an approval rule for a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePullRequestApprovalRule"),
            headers=[
                param[XAmzTargetCreatePullRequestApprovalRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_pull_request_approval_rule_error_mapper,
            request_options=request_options,
        )

    async def create_unreferenced_merge_commit(
        self,
        x_amz_target: XAmzTargetCreateUnreferencedMergeCommitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateUnreferencedMergeCommitErrorBody]:
        """Creates an unreferenced commit that represents the result of merging two branches using a specified merge
        strategy. This can help you determine the outcome of a potential merge. This API cannot be used with the
        fast-forward merge strategy because that strategy does not create a merge commit. This unreferenced merge commit
        can only be accessed using the GetCommit API or through git commands such as git fetch. To retrieve this commit,
        you must specify its commit ID or otherwise reference it.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateUnreferencedMergeCommit"),
            headers=[
                param[XAmzTargetCreateUnreferencedMergeCommitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_unreferenced_merge_commit_error_mapper,
            request_options=request_options,
        )

    async def delete_comment_content(
        self,
        x_amz_target: XAmzTargetDeleteCommentContentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteCommentContentErrorBody]:
        """Deletes the content of a comment made on a change, file, or commit in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteCommentContent"),
            headers=[
                param[XAmzTargetDeleteCommentContentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_comment_content_error_mapper,
            request_options=request_options,
        )

    async def delete_pull_request_approval_rule(
        self,
        x_amz_target: XAmzTargetDeletePullRequestApprovalRuleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePullRequestApprovalRuleErrorBody]:
        """Deletes an approval rule from a specified pull request. Approval rules can be deleted from a pull request
        only if the pull request is open, and if the approval rule was created specifically for a pull request and not
        generated from an approval rule template associated with the repository where the pull request was created. You
        cannot delete an approval rule from a merged or closed pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePullRequestApprovalRule"),
            headers=[
                param[XAmzTargetDeletePullRequestApprovalRuleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_pull_request_approval_rule_error_mapper,
            request_options=request_options,
        )

    async def describe_pull_request_events(
        self,
        x_amz_target: XAmzTargetDescribePullRequestEventsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePullRequestEventsErrorBody]:
        """Returns information about one or more pull request events.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePullRequestEvents"),
            headers=[
                param[XAmzTargetDescribePullRequestEventsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_pull_request_events_error_mapper,
            request_options=request_options,
        )

    async def evaluate_pull_request_approval_rules(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, EvaluatePullRequestApprovalRulesErrorBody]:
        """Evaluates whether a pull request has met all the conditions specified in its associated approval rules.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#EvaluatePullRequestApprovalRules"),
            headers=[
                param[XAmzTargetAwsCodeCommitOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=evaluate_pull_request_approval_rules_error_mapper,
            request_options=request_options,
        )

    async def get_blob(
        self, x_amz_target: XAmzTargetGetBlobOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBlobErrorBody]:
        """Returns the base-64 encoded content of an individual blob in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBlob"),
            headers=[
                param[XAmzTargetGetBlobOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_blob_error_mapper,
            request_options=request_options,
        )

    async def get_blob_differences(
        self,
        x_amz_target: XAmzTargetGetBlobDifferencesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBlobDifferencesErrorBody]:
        """Returns a structured, line-level diff between two blob versions in a repository. The diff is returned as an
        ordered list of hunks, where each hunk represents a contiguous run of changed lines together with any
        surrounding unchanged context lines. Results are paginated. Use MaxResults and NextToken to retrieve additional
        pages. For the typical usage workflow, see GetDifferences.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBlobDifferences"),
            headers=[
                param[XAmzTargetGetBlobDifferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_blob_differences_error_mapper,
            request_options=request_options,
        )

    async def get_comment_reactions(
        self,
        x_amz_target: XAmzTargetGetCommentReactionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCommentReactionsErrorBody]:
        """Returns information about reactions to a specified comment ID. Reactions from users who have been deleted
        will not be included in the count.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCommentReactions"),
            headers=[
                param[XAmzTargetGetCommentReactionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_comment_reactions_error_mapper,
            request_options=request_options,
        )

    async def get_differences(
        self, x_amz_target: XAmzTargetGetDifferencesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetDifferencesErrorBody]:
        """Returns information about the differences in a valid commit specifier (such as a branch, tag, HEAD, commit
        ID, or other fully qualified reference). Results can be limited to a specified path. For line-level diff
        details, pass the beforeBlob.blobId and afterBlob.blobId values from a Difference object to GetBlobDifferences.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetDifferences"),
            headers=[
                param[XAmzTargetGetDifferencesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_differences_error_mapper,
            request_options=request_options,
        )

    async def get_folder(
        self, x_amz_target: XAmzTargetGetFolderOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetFolderErrorBody]:
        """Returns the contents of a specified folder in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetFolder"),
            headers=[
                param[XAmzTargetGetFolderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_folder_error_mapper,
            request_options=request_options,
        )

    async def get_merge_commit(
        self, x_amz_target: XAmzTargetGetMergeCommitOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMergeCommitErrorBody]:
        """Returns information about a specified merge commit.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetMergeCommit"),
            headers=[
                param[XAmzTargetGetMergeCommitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_merge_commit_error_mapper,
            request_options=request_options,
        )

    async def get_merge_options(
        self, x_amz_target: XAmzTargetGetMergeOptionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMergeOptionsErrorBody]:
        """Returns information about the merge options available for merging two specified branches. For details about
        why a merge option is not available, use GetMergeConflicts or DescribeMergeConflicts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetMergeOptions"),
            headers=[
                param[XAmzTargetGetMergeOptionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_merge_options_error_mapper,
            request_options=request_options,
        )

    async def get_pull_request_approval_states(
        self,
        x_amz_target: XAmzTargetGetPullRequestApprovalStatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPullRequestApprovalStatesErrorBody]:
        """Gets information about the approval states for a specified pull request. Approval states only apply to pull
        requests that have one or more approval rules applied to them.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPullRequestApprovalStates"),
            headers=[
                param[XAmzTargetGetPullRequestApprovalStatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_pull_request_approval_states_error_mapper,
            request_options=request_options,
        )

    async def get_pull_request_override_state(
        self,
        x_amz_target: XAmzTargetGetPullRequestOverrideStateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPullRequestOverrideStateErrorBody]:
        """Returns information about whether approval rules have been set aside (overridden) for a pull request, and if
        so, the Amazon Resource Name (ARN) of the user or identity that overrode the rules and their requirements for
        the pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPullRequestOverrideState"),
            headers=[
                param[XAmzTargetGetPullRequestOverrideStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_pull_request_override_state_error_mapper,
            request_options=request_options,
        )

    async def list_associated_approval_rule_templates_for_repository(
        self,
        x_amz_target: XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAssociatedApprovalRuleTemplatesForRepositoryErrorBody]:
        """Lists all approval rule templates that are associated with a specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAssociatedApprovalRuleTemplatesForRepository"),
            headers=[
                param[XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_associated_approval_rule_templates_for_repository_error_mapper,
            request_options=request_options,
        )

    async def list_branches(
        self, x_amz_target: XAmzTargetListBranchesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListBranchesErrorBody]:
        """Gets information about one or more branches in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListBranches"),
            headers=[
                param[XAmzTargetListBranchesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_branches_error_mapper,
            request_options=request_options,
        )

    async def list_file_commit_history(
        self,
        x_amz_target: XAmzTargetListFileCommitHistoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListFileCommitHistoryErrorBody]:
        """Retrieves a list of commits and changes to a specified file.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListFileCommitHistory"),
            headers=[
                param[XAmzTargetListFileCommitHistoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_file_commit_history_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Gets information about Amazon Web Servicestags for a specified Amazon Resource Name (ARN) in CodeCommit. For
        a list of valid resources in CodeCommit, see CodeCommit Resources and Operations in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def merge_branches_by_fast_forward(
        self,
        x_amz_target: XAmzTargetMergeBranchesByFastForwardOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergeBranchesByFastForwardErrorBody]:
        """Merges two branches using the fast-forward merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergeBranchesByFastForward"),
            headers=[
                param[XAmzTargetMergeBranchesByFastForwardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=merge_branches_by_fast_forward_error_mapper,
            request_options=request_options,
        )

    async def merge_branches_by_squash(
        self,
        x_amz_target: XAmzTargetMergeBranchesBySquashOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergeBranchesBySquashErrorBody]:
        """Merges two branches using the squash merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergeBranchesBySquash"),
            headers=[
                param[XAmzTargetMergeBranchesBySquashOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=merge_branches_by_squash_error_mapper,
            request_options=request_options,
        )

    async def merge_branches_by_three_way(
        self,
        x_amz_target: XAmzTargetMergeBranchesByThreeWayOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergeBranchesByThreeWayErrorBody]:
        """Merges two specified branches using the three-way merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergeBranchesByThreeWay"),
            headers=[
                param[XAmzTargetMergeBranchesByThreeWayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=merge_branches_by_three_way_error_mapper,
            request_options=request_options,
        )

    async def merge_pull_request_by_fast_forward(
        self,
        x_amz_target: XAmzTargetMergePullRequestByFastForwardOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergePullRequestByFastForwardErrorBody]:
        """Attempts to merge the source commit of a pull request into the specified destination branch for that pull
        request at the specified commit using the fast-forward merge strategy. If the merge is successful, it closes the
        pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergePullRequestByFastForward"),
            headers=[
                param[XAmzTargetMergePullRequestByFastForwardOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=merge_pull_request_by_fast_forward_error_mapper,
            request_options=request_options,
        )

    async def merge_pull_request_by_squash(
        self,
        x_amz_target: XAmzTargetMergePullRequestBySquashOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergePullRequestBySquashErrorBody]:
        """Attempts to merge the source commit of a pull request into the specified destination branch for that pull
        request at the specified commit using the squash merge strategy. If the merge is successful, it closes the pull
        request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergePullRequestBySquash"),
            headers=[
                param[XAmzTargetMergePullRequestBySquashOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=merge_pull_request_by_squash_error_mapper,
            request_options=request_options,
        )

    async def merge_pull_request_by_three_way(
        self,
        x_amz_target: XAmzTargetMergePullRequestByThreeWayOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, MergePullRequestByThreeWayErrorBody]:
        """Attempts to merge the source commit of a pull request into the specified destination branch for that pull
        request at the specified commit using the three-way merge strategy. If the merge is successful, it closes the
        pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#MergePullRequestByThreeWay"),
            headers=[
                param[XAmzTargetMergePullRequestByThreeWayOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=merge_pull_request_by_three_way_error_mapper,
            request_options=request_options,
        )

    async def override_pull_request_approval_rules(
        self,
        x_amz_target: XAmzTargetOverridePullRequestApprovalRulesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, OverridePullRequestApprovalRulesErrorBody]:
        """Sets aside (overrides) all approval rule requirements for a specified pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#OverridePullRequestApprovalRules"),
            headers=[
                param[XAmzTargetOverridePullRequestApprovalRulesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=override_pull_request_approval_rules_error_mapper,
            request_options=request_options,
        )

    async def post_comment_for_compared_commit(
        self,
        x_amz_target: XAmzTargetPostCommentForComparedCommitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostCommentForComparedCommitErrorBody]:
        """Posts a comment on the comparison between two commits.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PostCommentForComparedCommit"),
            headers=[
                param[XAmzTargetPostCommentForComparedCommitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=post_comment_for_compared_commit_error_mapper,
            request_options=request_options,
        )

    async def post_comment_for_pull_request(
        self,
        x_amz_target: XAmzTargetPostCommentForPullRequestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PostCommentForPullRequestErrorBody]:
        """Posts a comment on a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PostCommentForPullRequest"),
            headers=[
                param[XAmzTargetPostCommentForPullRequestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=post_comment_for_pull_request_error_mapper,
            request_options=request_options,
        )

    async def post_comment_reply(
        self, x_amz_target: XAmzTargetPostCommentReplyOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PostCommentReplyErrorBody]:
        """Posts a comment in reply to an existing comment on a comparison between commits or a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PostCommentReply"),
            headers=[
                param[XAmzTargetPostCommentReplyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=post_comment_reply_error_mapper,
            request_options=request_options,
        )

    async def put_comment_reaction(
        self,
        x_amz_target: XAmzTargetPutCommentReactionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutCommentReactionErrorBody]:
        """Adds or updates a reaction to a specified comment for the user whose identity is used to make the request.
        You can only add or update a reaction for yourself. You cannot add, modify, or delete a reaction for another
        user.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutCommentReaction"),
            headers=[
                param[XAmzTargetPutCommentReactionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_comment_reaction_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Adds or updates tags for a resource in CodeCommit. For a list of valid resources in CodeCommit, see
        CodeCommit Resources and Operations in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Removes tags for a resource in CodeCommit. For a list of valid resources in CodeCommit, see CodeCommit
        Resources and Operations in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_approval_rule_template_content(
        self,
        x_amz_target: XAmzTargetUpdateApprovalRuleTemplateContentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateApprovalRuleTemplateContentErrorBody]:
        """Updates the content of an approval rule template. You can change the number of required approvals, the
        membership of the approval rule, and whether an approval pool is defined.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateApprovalRuleTemplateContent"),
            headers=[
                param[XAmzTargetUpdateApprovalRuleTemplateContentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_approval_rule_template_content_error_mapper,
            request_options=request_options,
        )

    async def update_approval_rule_template_description(
        self,
        x_amz_target: XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateApprovalRuleTemplateDescriptionErrorBody]:
        """Updates the description for a specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateApprovalRuleTemplateDescription"),
            headers=[
                param[XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_approval_rule_template_description_error_mapper,
            request_options=request_options,
        )

    async def update_approval_rule_template_name(
        self,
        x_amz_target: XAmzTargetUpdateApprovalRuleTemplateNameOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateApprovalRuleTemplateNameErrorBody]:
        """Updates the name of a specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateApprovalRuleTemplateName"),
            headers=[
                param[XAmzTargetUpdateApprovalRuleTemplateNameOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_approval_rule_template_name_error_mapper,
            request_options=request_options,
        )

    async def update_default_branch(
        self,
        x_amz_target: XAmzTargetUpdateDefaultBranchOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateDefaultBranchErrorBody]:
        """Sets or changes the default branch name for the specified repository. If you use this operation to change the
        default branch name to the current default branch name, a success message is returned even though the default
        branch did not change.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateDefaultBranch"),
            headers=[
                param[XAmzTargetUpdateDefaultBranchOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_default_branch_error_mapper,
            request_options=request_options,
        )

    async def update_pull_request_approval_rule_content(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestApprovalRuleContentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePullRequestApprovalRuleContentErrorBody]:
        """Updates the structure of an approval rule created specifically for a pull request. For example, you can
        change the number of required approvers and the approval pool for approvers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePullRequestApprovalRuleContent"),
            headers=[
                param[XAmzTargetUpdatePullRequestApprovalRuleContentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_pull_request_approval_rule_content_error_mapper,
            request_options=request_options,
        )

    async def update_pull_request_approval_state(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestApprovalStateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePullRequestApprovalStateErrorBody]:
        """Updates the state of a user's approval on a pull request. The user is derived from the signed-in account when
        the request is made.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePullRequestApprovalState"),
            headers=[
                param[XAmzTargetUpdatePullRequestApprovalStateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_pull_request_approval_state_error_mapper,
            request_options=request_options,
        )

    async def update_pull_request_description(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestDescriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePullRequestDescriptionErrorBody]:
        """Replaces the contents of the description of a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePullRequestDescription"),
            headers=[
                param[XAmzTargetUpdatePullRequestDescriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_pull_request_description_error_mapper,
            request_options=request_options,
        )

    async def update_pull_request_status(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePullRequestStatusErrorBody]:
        """Updates the status of a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePullRequestStatus"),
            headers=[
                param[XAmzTargetUpdatePullRequestStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_pull_request_status_error_mapper,
            request_options=request_options,
        )

    async def update_pull_request_title(
        self,
        x_amz_target: XAmzTargetUpdatePullRequestTitleOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePullRequestTitleErrorBody]:
        """Replaces the title of a pull request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePullRequestTitle"),
            headers=[
                param[XAmzTargetUpdatePullRequestTitleOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_pull_request_title_error_mapper,
            request_options=request_options,
        )

    async def update_repository_description(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryDescriptionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRepositoryDescriptionErrorBody]:
        """Sets or changes the comment or description for a repository. The description field for a repository accepts
        all HTML characters and all valid Unicode characters. Applications that do not HTML-encode the description and
        display it in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the
        description field in any application that uses this API to display the repository description on a webpage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRepositoryDescription"),
            headers=[
                param[XAmzTargetUpdateRepositoryDescriptionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_repository_description_error_mapper,
            request_options=request_options,
        )

    async def update_repository_encryption_key(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryEncryptionKeyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRepositoryEncryptionKeyErrorBody]:
        """Updates the Key Management Service encryption key used to encrypt and decrypt a CodeCommit repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRepositoryEncryptionKey"),
            headers=[
                param[XAmzTargetUpdateRepositoryEncryptionKeyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_repository_encryption_key_error_mapper,
            request_options=request_options,
        )

    async def update_repository_name(
        self,
        x_amz_target: XAmzTargetUpdateRepositoryNameOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateRepositoryNameErrorBody]:
        """Renames a repository. The repository name must be unique across the calling Amazon Web Services account.
        Repository names are limited to 100 alphanumeric, dash, and underscore characters, and cannot include certain
        characters. The suffix .git is prohibited. For more information about the limits on repository names, see Quotas
        in the CodeCommit User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateRepositoryName"),
            headers=[
                param[XAmzTargetUpdateRepositoryNameOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_repository_name_error_mapper,
            request_options=request_options,
        )
