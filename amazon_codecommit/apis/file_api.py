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
from ..errors.delete_file_error import DeleteFileErrorBody, delete_file_error_mapper
from ..errors.get_file_error import GetFileErrorBody, get_file_error_mapper
from ..errors.put_file_error import PutFileErrorBody, put_file_error_mapper
from ..models.enums.x_amz_target_aws_code_commit_file_api import XAmzTargetAwsCodeCommitFileApiOrStr
from ..models.enums.x_amz_target_get_file import XAmzTargetGetFileOrStr
from ..models.enums.x_amz_target_put_file import XAmzTargetPutFileOrStr
from ..server.server import Server


class FileApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FileApiWithRawResponse(client, server, auth)

    def delete_file(
        self, x_amz_target: XAmzTargetAwsCodeCommitFileApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a specified file from a specified branch. A commit is created on the branch that contains the
        revision. The file still exists in the commits earlier to the commit that contains the deletion.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchDoesNotExistException; BranchNameIsTagNameException; BranchNameRequiredException;
                CommitMessageLengthExceededException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileDoesNotExistException; InvalidBranchNameException; InvalidEmailException;
                InvalidParentCommitIdException; InvalidPathException; InvalidRepositoryNameException;
                NameLengthExceededException; ParentCommitDoesNotExistException; ParentCommitIdOutdatedException;
                ParentCommitIdRequiredException; PathRequiredException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_file(x_amz_target, request_options=request_options))

    def get_file(
        self, x_amz_target: XAmzTargetGetFileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the base-64 encoded contents of a specified file and its metadata.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException; FileDoesNotExistException;
                FileTooLargeException; InvalidCommitException; InvalidPathException; InvalidRepositoryNameException;
                PathRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_file(x_amz_target, request_options=request_options))

    def put_file(
        self, x_amz_target: XAmzTargetPutFileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds or updates a file in a branch in an CodeCommit repository, and generates a commit for the addition in
        the specified branch.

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
                EncryptionKeyUnavailableException; FileContentRequiredException; FileContentSizeLimitExceededException;
                FileNameConflictsWithDirectoryNameException; FilePathConflictsWithSubmodulePathException;
                FolderContentSizeLimitExceededException; InvalidBranchNameException; InvalidDeletionParameterException;
                InvalidEmailException; InvalidFileModeException; InvalidParentCommitIdException; InvalidPathException;
                InvalidRepositoryNameException; NameLengthExceededException; ParentCommitDoesNotExistException;
                ParentCommitIdOutdatedException; ParentCommitIdRequiredException; PathRequiredException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException; SameFileContentException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_file(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> FileApiWithRawResponse:
        return self._with_raw_response


class AsyncFileApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFileApiWithRawResponse(client, server, auth)

    async def delete_file(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitFileApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specified file from a specified branch. A commit is created on the branch that contains the
        revision. The file still exists in the commits earlier to the commit that contains the deletion.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchDoesNotExistException; BranchNameIsTagNameException; BranchNameRequiredException;
                CommitMessageLengthExceededException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileDoesNotExistException; InvalidBranchNameException; InvalidEmailException;
                InvalidParentCommitIdException; InvalidPathException; InvalidRepositoryNameException;
                NameLengthExceededException; ParentCommitDoesNotExistException; ParentCommitIdOutdatedException;
                ParentCommitIdRequiredException; PathRequiredException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_file(x_amz_target, request_options=request_options))

    async def get_file(
        self, x_amz_target: XAmzTargetGetFileOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the base-64 encoded contents of a specified file and its metadata.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException; FileDoesNotExistException;
                FileTooLargeException; InvalidCommitException; InvalidPathException; InvalidRepositoryNameException;
                PathRequiredException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_file(x_amz_target, request_options=request_options))

    async def put_file(
        self, x_amz_target: XAmzTargetPutFileOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds or updates a file in a branch in an CodeCommit repository, and generates a commit for the addition in
        the specified branch.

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
                EncryptionKeyUnavailableException; FileContentRequiredException; FileContentSizeLimitExceededException;
                FileNameConflictsWithDirectoryNameException; FilePathConflictsWithSubmodulePathException;
                FolderContentSizeLimitExceededException; InvalidBranchNameException; InvalidDeletionParameterException;
                InvalidEmailException; InvalidFileModeException; InvalidParentCommitIdException; InvalidPathException;
                InvalidRepositoryNameException; NameLengthExceededException; ParentCommitDoesNotExistException;
                ParentCommitIdOutdatedException; ParentCommitIdRequiredException; PathRequiredException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException; SameFileContentException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.put_file(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFileApiWithRawResponse:
        return self._with_raw_response


class FileApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_file(
        self, x_amz_target: XAmzTargetAwsCodeCommitFileApiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteFileErrorBody]:
        """Deletes a specified file from a specified branch. A commit is created on the branch that contains the
        revision. The file still exists in the commits earlier to the commit that contains the deletion.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFile"),
            headers=[
                param[XAmzTargetAwsCodeCommitFileApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_file_error_mapper,
            request_options=request_options,
        )

    def get_file(
        self, x_amz_target: XAmzTargetGetFileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetFileErrorBody]:
        """Returns the base-64 encoded contents of a specified file and its metadata.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetFile"),
            headers=[
                param[XAmzTargetGetFileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_file_error_mapper,
            request_options=request_options,
        )

    def put_file(
        self, x_amz_target: XAmzTargetPutFileOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutFileErrorBody]:
        """Adds or updates a file in a branch in an CodeCommit repository, and generates a commit for the addition in
        the specified branch.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutFile"),
            headers=[
                param[XAmzTargetPutFileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_file_error_mapper,
            request_options=request_options,
        )


class AsyncFileApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_file(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitFileApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteFileErrorBody]:
        """Deletes a specified file from a specified branch. A commit is created on the branch that contains the
        revision. The file still exists in the commits earlier to the commit that contains the deletion.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteFile"),
            headers=[
                param[XAmzTargetAwsCodeCommitFileApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_file_error_mapper,
            request_options=request_options,
        )

    async def get_file(
        self, x_amz_target: XAmzTargetGetFileOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetFileErrorBody]:
        """Returns the base-64 encoded contents of a specified file and its metadata.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetFile"),
            headers=[
                param[XAmzTargetGetFileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_file_error_mapper,
            request_options=request_options,
        )

    async def put_file(
        self, x_amz_target: XAmzTargetPutFileOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutFileErrorBody]:
        """Adds or updates a file in a branch in an CodeCommit repository, and generates a commit for the addition in
        the specified branch.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutFile"),
            headers=[
                param[XAmzTargetPutFileOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_file_error_mapper,
            request_options=request_options,
        )
