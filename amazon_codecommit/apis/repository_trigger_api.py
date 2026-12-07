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
from ..errors.get_repository_triggers_error import GetRepositoryTriggersErrorBody, get_repository_triggers_error_mapper
from ..errors.put_repository_triggers_error import PutRepositoryTriggersErrorBody, put_repository_triggers_error_mapper
from ..errors.test_repository_triggers_error import (
    TestRepositoryTriggersErrorBody,
    test_repository_triggers_error_mapper,
)
from ..models.enums.x_amz_target_aws_code_commit_repository_trigger_api import (
    XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr,
)
from ..models.enums.x_amz_target_put_repository_triggers import XAmzTargetPutRepositoryTriggersOrStr
from ..models.enums.x_amz_target_test_repository_triggers import XAmzTargetTestRepositoryTriggersOrStr
from ..server.server import Server


class RepositoryTriggerApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RepositoryTriggerApiWithRawResponse(client, server, auth)

    def get_repository_triggers(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about triggers configured for a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_repository_triggers(x_amz_target, request_options=request_options))

    def put_repository_triggers(
        self, x_amz_target: XAmzTargetPutRepositoryTriggersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Replaces all triggers for a repository. Used to create or delete triggers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryNameException; InvalidRepositoryTriggerBranchNameException;
                InvalidRepositoryTriggerCustomDataException; InvalidRepositoryTriggerDestinationArnException;
                InvalidRepositoryTriggerEventsException; InvalidRepositoryTriggerNameException;
                InvalidRepositoryTriggerRegionException; MaximumBranchesExceededException;
                MaximumRepositoryTriggersExceededException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; RepositoryTriggerBranchNameListRequiredException;
                RepositoryTriggerDestinationArnRequiredException; RepositoryTriggerEventsListRequiredException;
                RepositoryTriggerNameRequiredException; RepositoryTriggersListRequiredException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.put_repository_triggers(x_amz_target, request_options=request_options))

    def test_repository_triggers(
        self,
        x_amz_target: XAmzTargetTestRepositoryTriggersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Tests the functionality of repository triggers by sending information to the trigger target. If real data is
        available in the repository, the test sends data from the last commit. If no data is available, sample data is
        generated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryNameException; InvalidRepositoryTriggerBranchNameException;
                InvalidRepositoryTriggerCustomDataException; InvalidRepositoryTriggerDestinationArnException;
                InvalidRepositoryTriggerEventsException; InvalidRepositoryTriggerNameException;
                InvalidRepositoryTriggerRegionException; MaximumBranchesExceededException;
                MaximumRepositoryTriggersExceededException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; RepositoryTriggerBranchNameListRequiredException;
                RepositoryTriggerDestinationArnRequiredException; RepositoryTriggerEventsListRequiredException;
                RepositoryTriggerNameRequiredException; RepositoryTriggersListRequiredException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.test_repository_triggers(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> RepositoryTriggerApiWithRawResponse:
        return self._with_raw_response


class AsyncRepositoryTriggerApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRepositoryTriggerApiWithRawResponse(client, server, auth)

    async def get_repository_triggers(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets information about triggers configured for a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_repository_triggers(x_amz_target, request_options=request_options)
        )

    async def put_repository_triggers(
        self,
        x_amz_target: XAmzTargetPutRepositoryTriggersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Replaces all triggers for a repository. Used to create or delete triggers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryNameException; InvalidRepositoryTriggerBranchNameException;
                InvalidRepositoryTriggerCustomDataException; InvalidRepositoryTriggerDestinationArnException;
                InvalidRepositoryTriggerEventsException; InvalidRepositoryTriggerNameException;
                InvalidRepositoryTriggerRegionException; MaximumBranchesExceededException;
                MaximumRepositoryTriggersExceededException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; RepositoryTriggerBranchNameListRequiredException;
                RepositoryTriggerDestinationArnRequiredException; RepositoryTriggerEventsListRequiredException;
                RepositoryTriggerNameRequiredException; RepositoryTriggersListRequiredException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_repository_triggers(x_amz_target, request_options=request_options)
        )

    async def test_repository_triggers(
        self,
        x_amz_target: XAmzTargetTestRepositoryTriggersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Tests the functionality of repository triggers by sending information to the trigger target. If real data is
        available in the repository, the test sends data from the last commit. If no data is available, sample data is
        generated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryNameException; InvalidRepositoryTriggerBranchNameException;
                InvalidRepositoryTriggerCustomDataException; InvalidRepositoryTriggerDestinationArnException;
                InvalidRepositoryTriggerEventsException; InvalidRepositoryTriggerNameException;
                InvalidRepositoryTriggerRegionException; MaximumBranchesExceededException;
                MaximumRepositoryTriggersExceededException; RepositoryDoesNotExistException;
                RepositoryNameRequiredException; RepositoryTriggerBranchNameListRequiredException;
                RepositoryTriggerDestinationArnRequiredException; RepositoryTriggerEventsListRequiredException;
                RepositoryTriggerNameRequiredException; RepositoryTriggersListRequiredException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.test_repository_triggers(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncRepositoryTriggerApiWithRawResponse:
        return self._with_raw_response


class RepositoryTriggerApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_repository_triggers(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRepositoryTriggersErrorBody]:
        """Gets information about triggers configured for a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRepositoryTriggers"),
            headers=[
                param[XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_repository_triggers_error_mapper,
            request_options=request_options,
        )

    def put_repository_triggers(
        self, x_amz_target: XAmzTargetPutRepositoryTriggersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutRepositoryTriggersErrorBody]:
        """Replaces all triggers for a repository. Used to create or delete triggers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRepositoryTriggers"),
            headers=[
                param[XAmzTargetPutRepositoryTriggersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_repository_triggers_error_mapper,
            request_options=request_options,
        )

    def test_repository_triggers(
        self,
        x_amz_target: XAmzTargetTestRepositoryTriggersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TestRepositoryTriggersErrorBody]:
        """Tests the functionality of repository triggers by sending information to the trigger target. If real data is
        available in the repository, the test sends data from the last commit. If no data is available, sample data is
        generated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestRepositoryTriggers"),
            headers=[
                param[XAmzTargetTestRepositoryTriggersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=test_repository_triggers_error_mapper,
            request_options=request_options,
        )


class AsyncRepositoryTriggerApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_repository_triggers(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetRepositoryTriggersErrorBody]:
        """Gets information about triggers configured for a repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRepositoryTriggers"),
            headers=[
                param[XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_repository_triggers_error_mapper,
            request_options=request_options,
        )

    async def put_repository_triggers(
        self,
        x_amz_target: XAmzTargetPutRepositoryTriggersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutRepositoryTriggersErrorBody]:
        """Replaces all triggers for a repository. Used to create or delete triggers.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutRepositoryTriggers"),
            headers=[
                param[XAmzTargetPutRepositoryTriggersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_repository_triggers_error_mapper,
            request_options=request_options,
        )

    async def test_repository_triggers(
        self,
        x_amz_target: XAmzTargetTestRepositoryTriggersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TestRepositoryTriggersErrorBody]:
        """Tests the functionality of repository triggers by sending information to the trigger target. If real data is
        available in the repository, the test sends data from the last commit. If no data is available, sample data is
        generated.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TestRepositoryTriggers"),
            headers=[
                param[XAmzTargetTestRepositoryTriggersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=test_repository_triggers_error_mapper,
            request_options=request_options,
        )
