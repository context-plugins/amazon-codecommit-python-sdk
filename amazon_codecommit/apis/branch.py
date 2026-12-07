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
from ..errors.create_branch_error import CreateBranchErrorBody, create_branch_error_mapper
from ..errors.delete_branch_error import DeleteBranchErrorBody, delete_branch_error_mapper
from ..errors.get_branch_error import GetBranchErrorBody, get_branch_error_mapper
from ..models.enums.x_amz_target_aws_code_commit_branch_api import XAmzTargetAwsCodeCommitBranchApiOrStr
from ..models.enums.x_amz_target_delete_branch import XAmzTargetDeleteBranchOrStr
from ..models.enums.x_amz_target_get_branch import XAmzTargetGetBranchOrStr
from ..server.server import Server


class Branch:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = BranchWithRawResponse(client, server, auth)

    def create_branch(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitBranchApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a branch in a repository and points the branch to a commit. Calling the create branch operation does
        not set a repository's default branch. To do this, call the update default branch operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchNameExistsException; BranchNameRequiredException; CommitDoesNotExistException;
                CommitIdRequiredException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException; InvalidBranchNameException;
                InvalidCommitIdException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_branch(x_amz_target, request_options=request_options))

    def delete_branch(
        self, x_amz_target: XAmzTargetDeleteBranchOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a branch from a repository, unless that branch is the default branch for the repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchNameRequiredException; DefaultBranchCannotBeDeletedException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidBranchNameException; InvalidRepositoryNameException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_branch(x_amz_target, request_options=request_options))

    def get_branch(
        self, x_amz_target: XAmzTargetGetBranchOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a repository branch, including its name and the last commit ID.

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
        return unwrap(self._with_raw_response.get_branch(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> BranchWithRawResponse:
        return self._with_raw_response


class AsyncBranch:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncBranchWithRawResponse(client, server, auth)

    async def create_branch(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitBranchApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a branch in a repository and points the branch to a commit. Calling the create branch operation does
        not set a repository's default branch. To do this, call the update default branch operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchNameExistsException; BranchNameRequiredException; CommitDoesNotExistException;
                CommitIdRequiredException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException; InvalidBranchNameException;
                InvalidCommitIdException; InvalidRepositoryNameException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_branch(x_amz_target, request_options=request_options))

    async def delete_branch(
        self, x_amz_target: XAmzTargetDeleteBranchOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a branch from a repository, unless that branch is the default branch for the repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BranchNameRequiredException; DefaultBranchCannotBeDeletedException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidBranchNameException; InvalidRepositoryNameException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_branch(x_amz_target, request_options=request_options))

    async def get_branch(
        self, x_amz_target: XAmzTargetGetBranchOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a repository branch, including its name and the last commit ID.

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
        return unwrap(await self._with_raw_response.get_branch(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncBranchWithRawResponse:
        return self._with_raw_response


class BranchWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_branch(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitBranchApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBranchErrorBody]:
        """Creates a branch in a repository and points the branch to a commit. Calling the create branch operation does
        not set a repository's default branch. To do this, call the update default branch operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateBranch"),
            headers=[
                param[XAmzTargetAwsCodeCommitBranchApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_branch_error_mapper,
            request_options=request_options,
        )

    def delete_branch(
        self, x_amz_target: XAmzTargetDeleteBranchOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBranchErrorBody]:
        """Deletes a branch from a repository, unless that branch is the default branch for the repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBranch"),
            headers=[
                param[XAmzTargetDeleteBranchOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_branch_error_mapper,
            request_options=request_options,
        )

    def get_branch(
        self, x_amz_target: XAmzTargetGetBranchOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBranchErrorBody]:
        """Returns information about a repository branch, including its name and the last commit ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBranch"),
            headers=[
                param[XAmzTargetGetBranchOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_branch_error_mapper,
            request_options=request_options,
        )


class AsyncBranchWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_branch(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitBranchApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateBranchErrorBody]:
        """Creates a branch in a repository and points the branch to a commit. Calling the create branch operation does
        not set a repository's default branch. To do this, call the update default branch operation.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateBranch"),
            headers=[
                param[XAmzTargetAwsCodeCommitBranchApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_branch_error_mapper,
            request_options=request_options,
        )

    async def delete_branch(
        self, x_amz_target: XAmzTargetDeleteBranchOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteBranchErrorBody]:
        """Deletes a branch from a repository, unless that branch is the default branch for the repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteBranch"),
            headers=[
                param[XAmzTargetDeleteBranchOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_branch_error_mapper,
            request_options=request_options,
        )

    async def get_branch(
        self, x_amz_target: XAmzTargetGetBranchOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetBranchErrorBody]:
        """Returns information about a repository branch, including its name and the last commit ID.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetBranch"),
            headers=[
                param[XAmzTargetGetBranchOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_branch_error_mapper,
            request_options=request_options,
        )
