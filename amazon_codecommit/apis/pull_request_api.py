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
from ..errors.create_pull_request_error import CreatePullRequestErrorBody, create_pull_request_error_mapper
from ..errors.get_pull_request_error import GetPullRequestErrorBody, get_pull_request_error_mapper
from ..errors.list_pull_requests_error import ListPullRequestsErrorBody, list_pull_requests_error_mapper
from ..models.enums.x_amz_target_aws_code_commit_pull_request_api import XAmzTargetAwsCodeCommitPullRequestApiOrStr
from ..models.enums.x_amz_target_get_pull_request import XAmzTargetGetPullRequestOrStr
from ..models.enums.x_amz_target_list_pull_requests import XAmzTargetListPullRequestsOrStr
from ..server.server import Server


class PullRequestApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PullRequestApiWithRawResponse(client, server, auth)

    def create_pull_request(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitPullRequestApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a pull request in the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientRequestTokenRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                IdempotencyParameterMismatchException; InvalidClientRequestTokenException; InvalidDescriptionException;
                InvalidReferenceNameException; InvalidRepositoryNameException; InvalidTargetException;
                InvalidTargetsException; InvalidTitleException; MaximumOpenPullRequestsExceededException;
                MultipleRepositoriesInPullRequestException; ReferenceDoesNotExistException;
                ReferenceNameRequiredException; ReferenceTypeNotSupportedException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; SourceAndDestinationAreSameException; TargetRequiredException;
                TargetsRequiredException; TitleRequiredException EncryptionIntegrityChecksFailedException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.create_pull_request(x_amz_target, request_options=request_options))

    def get_pull_request(
        self, x_amz_target: XAmzTargetGetPullRequestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a pull request in a specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidPullRequestIdException; PullRequestDoesNotExistException; PullRequestIdRequiredException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_pull_request(x_amz_target, request_options=request_options))

    def list_pull_requests(
        self, x_amz_target: XAmzTargetListPullRequestsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of pull requests for a specified repository. The return list can be refined by pull request
        status or pull request author ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthorDoesNotExistException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException; InvalidAuthorArnException;
                InvalidContinuationTokenException; InvalidMaxResultsException; InvalidPullRequestStatusException;
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_pull_requests(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> PullRequestApiWithRawResponse:
        return self._with_raw_response


class AsyncPullRequestApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPullRequestApiWithRawResponse(client, server, auth)

    async def create_pull_request(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitPullRequestApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a pull request in the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ClientRequestTokenRequiredException; EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                IdempotencyParameterMismatchException; InvalidClientRequestTokenException; InvalidDescriptionException;
                InvalidReferenceNameException; InvalidRepositoryNameException; InvalidTargetException;
                InvalidTargetsException; InvalidTitleException; MaximumOpenPullRequestsExceededException;
                MultipleRepositoriesInPullRequestException; ReferenceDoesNotExistException;
                ReferenceNameRequiredException; ReferenceTypeNotSupportedException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; SourceAndDestinationAreSameException; TargetRequiredException;
                TargetsRequiredException; TitleRequiredException EncryptionIntegrityChecksFailedException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.create_pull_request(x_amz_target, request_options=request_options))

    async def get_pull_request(
        self, x_amz_target: XAmzTargetGetPullRequestOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about a pull request in a specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidPullRequestIdException; PullRequestDoesNotExistException; PullRequestIdRequiredException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_pull_request(x_amz_target, request_options=request_options))

    async def list_pull_requests(
        self, x_amz_target: XAmzTargetListPullRequestsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns a list of pull requests for a specified repository. The return list can be refined by pull request
        status or pull request author ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AuthorDoesNotExistException; EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException; InvalidAuthorArnException;
                InvalidContinuationTokenException; InvalidMaxResultsException; InvalidPullRequestStatusException;
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_pull_requests(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncPullRequestApiWithRawResponse:
        return self._with_raw_response


class PullRequestApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_pull_request(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitPullRequestApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePullRequestErrorBody]:
        """Creates a pull request in the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePullRequest"),
            headers=[
                param[XAmzTargetAwsCodeCommitPullRequestApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_pull_request_error_mapper,
            request_options=request_options,
        )

    def get_pull_request(
        self, x_amz_target: XAmzTargetGetPullRequestOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPullRequestErrorBody]:
        """Gets information about a pull request in a specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPullRequest"),
            headers=[
                param[XAmzTargetGetPullRequestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_pull_request_error_mapper,
            request_options=request_options,
        )

    def list_pull_requests(
        self, x_amz_target: XAmzTargetListPullRequestsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPullRequestsErrorBody]:
        """Returns a list of pull requests for a specified repository. The return list can be refined by pull request
        status or pull request author ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPullRequests"),
            headers=[
                param[XAmzTargetListPullRequestsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_pull_requests_error_mapper,
            request_options=request_options,
        )


class AsyncPullRequestApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_pull_request(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitPullRequestApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePullRequestErrorBody]:
        """Creates a pull request in the specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePullRequest"),
            headers=[
                param[XAmzTargetAwsCodeCommitPullRequestApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_pull_request_error_mapper,
            request_options=request_options,
        )

    async def get_pull_request(
        self, x_amz_target: XAmzTargetGetPullRequestOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetPullRequestErrorBody]:
        """Gets information about a pull request in a specified repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPullRequest"),
            headers=[
                param[XAmzTargetGetPullRequestOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_pull_request_error_mapper,
            request_options=request_options,
        )

    async def list_pull_requests(
        self, x_amz_target: XAmzTargetListPullRequestsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPullRequestsErrorBody]:
        """Returns a list of pull requests for a specified repository. The return list can be refined by pull request
        status or pull request author ARN.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPullRequests"),
            headers=[
                param[XAmzTargetListPullRequestsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_pull_requests_error_mapper,
            request_options=request_options,
        )
