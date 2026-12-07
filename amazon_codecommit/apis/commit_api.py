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
from ..errors.batch_get_commits_error import BatchGetCommitsErrorBody, batch_get_commits_error_mapper
from ..errors.create_commit_error import CreateCommitErrorBody, create_commit_error_mapper
from ..errors.get_commit_error import GetCommitErrorBody, get_commit_error_mapper
from ..models.enums.x_amz_target_aws_code_commit_commit_api import XAmzTargetAwsCodeCommitCommitApiOrStr
from ..models.enums.x_amz_target_create_commit import XAmzTargetCreateCommitOrStr
from ..models.enums.x_amz_target_get_commit import XAmzTargetGetCommitOrStr
from ..server.server import Server


class CommitApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CommitApiWithRawResponse(client, server, auth)

    def batch_get_commits(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitCommitApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the contents of one or more commits in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitIdsLimitExceededException; CommitIdsListRequiredException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_commits(x_amz_target, request_options=request_options))

    def create_commit(
        self, x_amz_target: XAmzTargetCreateCommitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a commit for a repository on the tip of a specified branch.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchDoesNotExistException; BranchNameIsTagNameException; BranchNameRequiredException;
                CommitMessageLengthExceededException; DirectoryNameConflictsWithFileNameException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; FileContentAndSourceFileSpecifiedException;
                FileContentSizeLimitExceededException; FileDoesNotExistException; FileEntryRequiredException;
                FileModeRequiredException; FileNameConflictsWithDirectoryNameException;
                FilePathConflictsWithSubmodulePathException; FolderContentSizeLimitExceededException;
                InvalidBranchNameException; InvalidDeletionParameterException; InvalidEmailException;
                InvalidFileModeException; InvalidParentCommitIdException; InvalidPathException;
                InvalidRepositoryNameException; MaximumFileEntriesExceededException; NameLengthExceededException;
                NoChangeException; ParentCommitDoesNotExistException; ParentCommitIdOutdatedException;
                ParentCommitIdRequiredException; PathRequiredException; PutFileEntryConflictException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException; RestrictedSourceFileException;
                SamePathRequestException; SourceFileOrContentRequiredException EncryptionIntegrityChecksFailedException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_commit(x_amz_target, request_options=request_options))

    def get_commit(
        self, x_amz_target: XAmzTargetGetCommitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a commit, including commit message and committer information.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitIdDoesNotExistException; CommitIdRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitIdException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_commit(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> CommitApiWithRawResponse:
        return self._with_raw_response


class AsyncCommitApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCommitApiWithRawResponse(client, server, auth)

    async def batch_get_commits(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitCommitApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about the contents of one or more commits in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitIdsLimitExceededException; CommitIdsListRequiredException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.batch_get_commits(x_amz_target, request_options=request_options))

    async def create_commit(
        self, x_amz_target: XAmzTargetCreateCommitOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a commit for a repository on the tip of a specified branch.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchDoesNotExistException; BranchNameIsTagNameException; BranchNameRequiredException;
                CommitMessageLengthExceededException; DirectoryNameConflictsWithFileNameException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; FileContentAndSourceFileSpecifiedException;
                FileContentSizeLimitExceededException; FileDoesNotExistException; FileEntryRequiredException;
                FileModeRequiredException; FileNameConflictsWithDirectoryNameException;
                FilePathConflictsWithSubmodulePathException; FolderContentSizeLimitExceededException;
                InvalidBranchNameException; InvalidDeletionParameterException; InvalidEmailException;
                InvalidFileModeException; InvalidParentCommitIdException; InvalidPathException;
                InvalidRepositoryNameException; MaximumFileEntriesExceededException; NameLengthExceededException;
                NoChangeException; ParentCommitDoesNotExistException; ParentCommitIdOutdatedException;
                ParentCommitIdRequiredException; PathRequiredException; PutFileEntryConflictException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException; RestrictedSourceFileException;
                SamePathRequestException; SourceFileOrContentRequiredException EncryptionIntegrityChecksFailedException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_commit(x_amz_target, request_options=request_options))

    async def get_commit(
        self, x_amz_target: XAmzTargetGetCommitOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a commit, including commit message and committer information.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitIdDoesNotExistException; CommitIdRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidCommitIdException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_commit(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncCommitApiWithRawResponse:
        return self._with_raw_response


class CommitApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_commits(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitCommitApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetCommitsErrorBody]:
        """Returns information about the contents of one or more commits in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetCommits"),
            headers=[
                param[XAmzTargetAwsCodeCommitCommitApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_commits_error_mapper,
            request_options=request_options,
        )

    def create_commit(
        self, x_amz_target: XAmzTargetCreateCommitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateCommitErrorBody]:
        """Creates a commit for a repository on the tip of a specified branch.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCommit"),
            headers=[
                param[XAmzTargetCreateCommitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_commit_error_mapper,
            request_options=request_options,
        )

    def get_commit(
        self, x_amz_target: XAmzTargetGetCommitOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCommitErrorBody]:
        """Returns information about a commit, including commit message and committer information.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCommit"),
            headers=[
                param[XAmzTargetGetCommitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_commit_error_mapper,
            request_options=request_options,
        )


class AsyncCommitApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_commits(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitCommitApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetCommitsErrorBody]:
        """Returns information about the contents of one or more commits in a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetCommits"),
            headers=[
                param[XAmzTargetAwsCodeCommitCommitApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_commits_error_mapper,
            request_options=request_options,
        )

    async def create_commit(
        self, x_amz_target: XAmzTargetCreateCommitOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateCommitErrorBody]:
        """Creates a commit for a repository on the tip of a specified branch.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateCommit"),
            headers=[
                param[XAmzTargetCreateCommitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_commit_error_mapper,
            request_options=request_options,
        )

    async def get_commit(
        self, x_amz_target: XAmzTargetGetCommitOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetCommitErrorBody]:
        """Returns information about a commit, including commit message and committer information.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetCommit"),
            headers=[
                param[XAmzTargetGetCommitOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_commit_error_mapper,
            request_options=request_options,
        )
