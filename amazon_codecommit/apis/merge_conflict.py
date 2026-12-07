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
from ..errors.batch_describe_merge_conflicts_error import (
    BatchDescribeMergeConflictsErrorBody,
    batch_describe_merge_conflicts_error_mapper,
)
from ..errors.describe_merge_conflicts_error import (
    DescribeMergeConflictsErrorBody,
    describe_merge_conflicts_error_mapper,
)
from ..errors.get_merge_conflicts_error import GetMergeConflictsErrorBody, get_merge_conflicts_error_mapper
from ..models.enums.x_amz_target_aws_code_commit_merge_conflict_api import XAmzTargetAwsCodeCommitMergeConflictApiOrStr
from ..models.enums.x_amz_target_describe_merge_conflicts import XAmzTargetDescribeMergeConflictsOrStr
from ..models.enums.x_amz_target_get_merge_conflicts import XAmzTargetGetMergeConflictsOrStr
from ..server.server import Server


class MergeConflict:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = MergeConflictWithRawResponse(client, server, auth)

    def batch_describe_merge_conflicts(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitMergeConflictApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using
        the squash or three-way merge strategy.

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
                InvalidContinuationTokenException; InvalidMaxConflictFilesException; InvalidMaxMergeHunksException;
                InvalidMergeOptionException; InvalidRepositoryNameException; MaximumFileContentToLoadExceededException;
                MaximumItemsToCompareExceededException; MergeOptionRequiredException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; TipsDivergenceExceededException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_describe_merge_conflicts(x_amz_target, request_options=request_options)
        )

    def describe_merge_conflicts(
        self,
        x_amz_target: XAmzTargetDescribeMergeConflictsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using
        the squash or three-way merge strategy. If the merge option for the attempted merge is specified as
        FAST_FORWARD_MERGE, an exception is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileDoesNotExistException; InvalidCommitException; InvalidConflictDetailLevelException;
                InvalidConflictResolutionStrategyException; InvalidContinuationTokenException;
                InvalidMaxMergeHunksException; InvalidMergeOptionException; InvalidPathException;
                InvalidRepositoryNameException; MaximumFileContentToLoadExceededException;
                MaximumItemsToCompareExceededException; MergeOptionRequiredException; PathRequiredException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException; TipsDivergenceExceededException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_merge_conflicts(x_amz_target, request_options=request_options))

    def get_merge_conflicts(
        self, x_amz_target: XAmzTargetGetMergeConflictsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about merge conflicts between the before and after commit IDs for a pull request in a
        repository.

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
                InvalidContinuationTokenException; InvalidDestinationCommitSpecifierException;
                InvalidMaxConflictFilesException; InvalidMergeOptionException; InvalidRepositoryNameException;
                InvalidSourceCommitSpecifierException; MaximumFileContentToLoadExceededException;
                MaximumItemsToCompareExceededException; MergeOptionRequiredException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; TipsDivergenceExceededException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_merge_conflicts(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> MergeConflictWithRawResponse:
        return self._with_raw_response


class AsyncMergeConflict:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncMergeConflictWithRawResponse(client, server, auth)

    async def batch_describe_merge_conflicts(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitMergeConflictApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using
        the squash or three-way merge strategy.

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
                InvalidContinuationTokenException; InvalidMaxConflictFilesException; InvalidMaxMergeHunksException;
                InvalidMergeOptionException; InvalidRepositoryNameException; MaximumFileContentToLoadExceededException;
                MaximumItemsToCompareExceededException; MergeOptionRequiredException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; TipsDivergenceExceededException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_describe_merge_conflicts(x_amz_target, request_options=request_options)
        )

    async def describe_merge_conflicts(
        self,
        x_amz_target: XAmzTargetDescribeMergeConflictsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using
        the squash or three-way merge strategy. If the merge option for the attempted merge is specified as
        FAST_FORWARD_MERGE, an exception is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: CommitDoesNotExistException; CommitRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                FileDoesNotExistException; InvalidCommitException; InvalidConflictDetailLevelException;
                InvalidConflictResolutionStrategyException; InvalidContinuationTokenException;
                InvalidMaxMergeHunksException; InvalidMergeOptionException; InvalidPathException;
                InvalidRepositoryNameException; MaximumFileContentToLoadExceededException;
                MaximumItemsToCompareExceededException; MergeOptionRequiredException; PathRequiredException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException; TipsDivergenceExceededException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_merge_conflicts(x_amz_target, request_options=request_options)
        )

    async def get_merge_conflicts(
        self,
        x_amz_target: XAmzTargetGetMergeConflictsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about merge conflicts between the before and after commit IDs for a pull request in a
        repository.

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
                InvalidContinuationTokenException; InvalidDestinationCommitSpecifierException;
                InvalidMaxConflictFilesException; InvalidMergeOptionException; InvalidRepositoryNameException;
                InvalidSourceCommitSpecifierException; MaximumFileContentToLoadExceededException;
                MaximumItemsToCompareExceededException; MergeOptionRequiredException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; TipsDivergenceExceededException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_merge_conflicts(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMergeConflictWithRawResponse:
        return self._with_raw_response


class MergeConflictWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_describe_merge_conflicts(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitMergeConflictApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDescribeMergeConflictsErrorBody]:
        """Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using
        the squash or three-way merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchDescribeMergeConflicts"),
            headers=[
                param[XAmzTargetAwsCodeCommitMergeConflictApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_describe_merge_conflicts_error_mapper,
            request_options=request_options,
        )

    def describe_merge_conflicts(
        self,
        x_amz_target: XAmzTargetDescribeMergeConflictsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMergeConflictsErrorBody]:
        """Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using
        the squash or three-way merge strategy. If the merge option for the attempted merge is specified as
        FAST_FORWARD_MERGE, an exception is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMergeConflicts"),
            headers=[
                param[XAmzTargetDescribeMergeConflictsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_merge_conflicts_error_mapper,
            request_options=request_options,
        )

    def get_merge_conflicts(
        self, x_amz_target: XAmzTargetGetMergeConflictsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetMergeConflictsErrorBody]:
        """Returns information about merge conflicts between the before and after commit IDs for a pull request in a
        repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetMergeConflicts"),
            headers=[
                param[XAmzTargetGetMergeConflictsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_merge_conflicts_error_mapper,
            request_options=request_options,
        )


class AsyncMergeConflictWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_describe_merge_conflicts(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitMergeConflictApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDescribeMergeConflictsErrorBody]:
        """Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using
        the squash or three-way merge strategy.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchDescribeMergeConflicts"),
            headers=[
                param[XAmzTargetAwsCodeCommitMergeConflictApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_describe_merge_conflicts_error_mapper,
            request_options=request_options,
        )

    async def describe_merge_conflicts(
        self,
        x_amz_target: XAmzTargetDescribeMergeConflictsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeMergeConflictsErrorBody]:
        """Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using
        the squash or three-way merge strategy. If the merge option for the attempted merge is specified as
        FAST_FORWARD_MERGE, an exception is thrown.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeMergeConflicts"),
            headers=[
                param[XAmzTargetDescribeMergeConflictsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_merge_conflicts_error_mapper,
            request_options=request_options,
        )

    async def get_merge_conflicts(
        self,
        x_amz_target: XAmzTargetGetMergeConflictsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetMergeConflictsErrorBody]:
        """Returns information about merge conflicts between the before and after commit IDs for a pull request in a
        repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetMergeConflicts"),
            headers=[
                param[XAmzTargetGetMergeConflictsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_merge_conflicts_error_mapper,
            request_options=request_options,
        )
