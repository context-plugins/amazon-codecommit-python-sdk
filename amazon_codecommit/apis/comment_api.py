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
from ..errors.get_comment_error import GetCommentErrorBody, get_comment_error_mapper
from ..errors.get_comments_for_compared_commit_error import (
    GetCommentsForComparedCommitErrorBody,
    get_comments_for_compared_commit_error_mapper,
)
from ..errors.get_comments_for_pull_request_error import (
    GetCommentsForPullRequestErrorBody,
    get_comments_for_pull_request_error_mapper,
)
from ..errors.update_comment_error import UpdateCommentErrorBody, update_comment_error_mapper
from ..models.enums.x_amz_target_aws_code_commit_comment_api import XAmzTargetAwsCodeCommitCommentApiOrStr
from ..models.enums.x_amz_target_get_comments_for_compared_commit import XAmzTargetGetCommentsForComparedCommitOrStr
from ..models.enums.x_amz_target_get_comments_for_pull_request import XAmzTargetGetCommentsForPullRequestOrStr
from ..models.enums.x_amz_target_update_comment import XAmzTargetUpdateCommentOrStr
from ..server.server import Server


class CommentApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CommentApiWithRawResponse(client, server, auth)

    def get_comment(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitCommentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the content of a comment made on a change, file, or commit in a repository. Reaction counts might
        include numbers from user identities who were deleted after the reaction was made. For a count of reactions from
        active identities, use GetCommentReactions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommentDeletedException; CommentDoesNotExistException; CommentIdRequiredException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidCommentIdException EncryptionIntegrityChecksFailedException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_comment(x_amz_target, request_options=request_options))

    def get_comments_for_compared_commit(
        self,
        x_amz_target: XAmzTargetGetCommentsForComparedCommitOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about comments made on the comparison between two commits. Reaction counts might include
        numbers from user identities who were deleted after the reaction was made. For a count of reactions from active
        identities, use GetCommentReactions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitIdRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitIdException; InvalidContinuationTokenException; InvalidMaxResultsException;
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_comments_for_compared_commit(x_amz_target, request_options=request_options)
        )

    def get_comments_for_pull_request(
        self,
        x_amz_target: XAmzTargetGetCommentsForPullRequestOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns comments made on a pull request. Reaction counts might include numbers from user identities who were
        deleted after the reaction was made. For a count of reactions from active identities, use GetCommentReactions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitIdRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitIdException; InvalidContinuationTokenException; InvalidMaxResultsException;
                InvalidPullRequestIdException; InvalidRepositoryNameException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                RepositoryNotAssociatedWithPullRequestException EncryptionIntegrityChecksFailedException ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.get_comments_for_pull_request(x_amz_target, request_options=request_options)
        )

    def update_comment(
        self, x_amz_target: XAmzTargetUpdateCommentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Replaces the contents of a comment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommentContentRequiredException; CommentContentSizeLimitExceededException;
                CommentDeletedException; CommentDoesNotExistException; CommentIdRequiredException;
                CommentNotCreatedByCallerException; InvalidCommentIdException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_comment(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CommentApiWithRawResponse:
        return self._with_raw_response


class AsyncCommentApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCommentApiWithRawResponse(client, server, auth)

    async def get_comment(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitCommentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the content of a comment made on a change, file, or commit in a repository. Reaction counts might
        include numbers from user identities who were deleted after the reaction was made. For a count of reactions from
        active identities, use GetCommentReactions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommentDeletedException; CommentDoesNotExistException; CommentIdRequiredException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidCommentIdException EncryptionIntegrityChecksFailedException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_comment(x_amz_target, request_options=request_options))

    async def get_comments_for_compared_commit(
        self,
        x_amz_target: XAmzTargetGetCommentsForComparedCommitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about comments made on the comparison between two commits. Reaction counts might include
        numbers from user identities who were deleted after the reaction was made. For a count of reactions from active
        identities, use GetCommentReactions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitIdRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitIdException; InvalidContinuationTokenException; InvalidMaxResultsException;
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_comments_for_compared_commit(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_comments_for_pull_request(
        self,
        x_amz_target: XAmzTargetGetCommentsForPullRequestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns comments made on a pull request. Reaction counts might include numbers from user identities who were
        deleted after the reaction was made. For a count of reactions from active identities, use GetCommentReactions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitIdRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitIdException; InvalidContinuationTokenException; InvalidMaxResultsException;
                InvalidPullRequestIdException; InvalidRepositoryNameException; PullRequestDoesNotExistException;
                PullRequestIdRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException;
                RepositoryNotAssociatedWithPullRequestException EncryptionIntegrityChecksFailedException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_comments_for_pull_request(x_amz_target, request_options=request_options)
        )

    async def update_comment(
        self, x_amz_target: XAmzTargetUpdateCommentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Replaces the contents of a comment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommentContentRequiredException; CommentContentSizeLimitExceededException;
                CommentDeletedException; CommentDoesNotExistException; CommentIdRequiredException;
                CommentNotCreatedByCallerException; InvalidCommentIdException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_comment(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCommentApiWithRawResponse:
        return self._with_raw_response


class CommentApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_comment(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitCommentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCommentErrorBody]:
        """Returns the content of a comment made on a change, file, or commit in a repository. Reaction counts might
        include numbers from user identities who were deleted after the reaction was made. For a count of reactions from
        active identities, use GetCommentReactions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComment"),
            headers=[
                param[XAmzTargetAwsCodeCommitCommentApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_comment_error_mapper,
            request_options=request_options,
        )

    def get_comments_for_compared_commit(
        self,
        x_amz_target: XAmzTargetGetCommentsForComparedCommitOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCommentsForComparedCommitErrorBody]:
        """Returns information about comments made on the comparison between two commits. Reaction counts might include
        numbers from user identities who were deleted after the reaction was made. For a count of reactions from active
        identities, use GetCommentReactions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCommentsForComparedCommit"),
            headers=[
                param[XAmzTargetGetCommentsForComparedCommitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_comments_for_compared_commit_error_mapper,
            request_options=request_options,
        )

    def get_comments_for_pull_request(
        self,
        x_amz_target: XAmzTargetGetCommentsForPullRequestOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCommentsForPullRequestErrorBody]:
        """Returns comments made on a pull request. Reaction counts might include numbers from user identities who were
        deleted after the reaction was made. For a count of reactions from active identities, use GetCommentReactions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCommentsForPullRequest"),
            headers=[
                param[XAmzTargetGetCommentsForPullRequestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_comments_for_pull_request_error_mapper,
            request_options=request_options,
        )

    def update_comment(
        self, x_amz_target: XAmzTargetUpdateCommentOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateCommentErrorBody]:
        """Replaces the contents of a comment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateComment"),
            headers=[
                param[XAmzTargetUpdateCommentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_comment_error_mapper,
            request_options=request_options,
        )


class AsyncCommentApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_comment(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitCommentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCommentErrorBody]:
        """Returns the content of a comment made on a change, file, or commit in a repository. Reaction counts might
        include numbers from user identities who were deleted after the reaction was made. For a count of reactions from
        active identities, use GetCommentReactions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetComment"),
            headers=[
                param[XAmzTargetAwsCodeCommitCommentApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_comment_error_mapper,
            request_options=request_options,
        )

    async def get_comments_for_compared_commit(
        self,
        x_amz_target: XAmzTargetGetCommentsForComparedCommitOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCommentsForComparedCommitErrorBody]:
        """Returns information about comments made on the comparison between two commits. Reaction counts might include
        numbers from user identities who were deleted after the reaction was made. For a count of reactions from active
        identities, use GetCommentReactions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCommentsForComparedCommit"),
            headers=[
                param[XAmzTargetGetCommentsForComparedCommitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_comments_for_compared_commit_error_mapper,
            request_options=request_options,
        )

    async def get_comments_for_pull_request(
        self,
        x_amz_target: XAmzTargetGetCommentsForPullRequestOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetCommentsForPullRequestErrorBody]:
        """Returns comments made on a pull request. Reaction counts might include numbers from user identities who were
        deleted after the reaction was made. For a count of reactions from active identities, use GetCommentReactions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCommentsForPullRequest"),
            headers=[
                param[XAmzTargetGetCommentsForPullRequestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_comments_for_pull_request_error_mapper,
            request_options=request_options,
        )

    async def update_comment(
        self, x_amz_target: XAmzTargetUpdateCommentOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateCommentErrorBody]:
        """Replaces the contents of a comment.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateComment"),
            headers=[
                param[XAmzTargetUpdateCommentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_comment_error_mapper,
            request_options=request_options,
        )
