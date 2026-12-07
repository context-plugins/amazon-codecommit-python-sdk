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
from ..errors.batch_get_repositories_error import BatchGetRepositoriesErrorBody, batch_get_repositories_error_mapper
from ..errors.create_repository_error import CreateRepositoryErrorBody, create_repository_error_mapper
from ..errors.delete_repository_error import DeleteRepositoryErrorBody, delete_repository_error_mapper
from ..errors.get_repository_error import GetRepositoryErrorBody, get_repository_error_mapper
from ..errors.list_repositories_error import ListRepositoriesErrorBody, list_repositories_error_mapper
from ..errors.list_repositories_for_approval_rule_template_error import (
    ListRepositoriesForApprovalRuleTemplateErrorBody,
    list_repositories_for_approval_rule_template_error_mapper,
)
from ..models.enums.x_amz_target_aws_code_commit_repository_api import XAmzTargetAwsCodeCommitRepositoryApiOrStr
from ..models.enums.x_amz_target_create_repository import XAmzTargetCreateRepositoryOrStr
from ..models.enums.x_amz_target_delete_repository import XAmzTargetDeleteRepositoryOrStr
from ..models.enums.x_amz_target_get_repository import XAmzTargetGetRepositoryOrStr
from ..models.enums.x_amz_target_list_repositories import XAmzTargetListRepositoriesOrStr
from ..models.enums.x_amz_target_list_repositories_for_approval_rule_template import (
    XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr,
)
from ..server.server import Server


class Repository:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RepositoryWithRawResponse(client, server, auth)

    def batch_get_repositories(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitRepositoryApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about one or more repositories. The description field for a repository accepts all HTML
        characters and all valid Unicode characters. Applications that do not HTML-encode the description and display it
        in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description
        field in any application that uses this API to display the repository description on a webpage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryNameException; MaximumRepositoryNamesExceededException;
                RepositoryNamesRequiredException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.batch_get_repositories(x_amz_target, request_options=request_options))

    def create_repository(
        self, x_amz_target: XAmzTargetCreateRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new, empty repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyInvalidIdException; EncryptionKeyInvalidUsageException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryDescriptionException; InvalidRepositoryNameException; InvalidSystemTagUsageException;
                InvalidTagsMapException; OperationNotAllowedException; RepositoryLimitExceededException;
                RepositoryNameExistsException; RepositoryNameRequiredException; TagPolicyException; TooManyTagsException
                ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_repository(x_amz_target, request_options=request_options))

    def delete_repository(
        self, x_amz_target: XAmzTargetDeleteRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a repository. If a specified repository was already deleted, a null repository ID is returned.
        Deleting a repository also deletes all associated objects and metadata. After a repository is deleted, all
        future push calls to the deleted repository fail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryNameException; RepositoryNameRequiredException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_repository(x_amz_target, request_options=request_options))

    def get_repository(
        self, x_amz_target: XAmzTargetGetRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a repository. The description field for a repository accepts all HTML characters
        and all valid Unicode characters. Applications that do not HTML-encode the description and display it in a
        webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description field in
        any application that uses this API to display the repository description on a webpage.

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
        return unwrap(self._with_raw_response.get_repository(x_amz_target, request_options=request_options))

    def list_repositories(
        self, x_amz_target: XAmzTargetListRepositoriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about one or more repositories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidContinuationTokenException; InvalidOrderException; InvalidSortByException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_repositories(x_amz_target, request_options=request_options))

    def list_repositories_for_approval_rule_template(
        self,
        x_amz_target: XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all repositories associated with the specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateDoesNotExistException; ApprovalRuleTemplateNameRequiredException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidApprovalRuleTemplateNameException;
                InvalidContinuationTokenException; InvalidMaxResultsException EncryptionIntegrityChecksFailedException
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_repositories_for_approval_rule_template(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> RepositoryWithRawResponse:
        return self._with_raw_response


class AsyncRepository:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRepositoryWithRawResponse(client, server, auth)

    async def batch_get_repositories(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitRepositoryApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about one or more repositories. The description field for a repository accepts all HTML
        characters and all valid Unicode characters. Applications that do not HTML-encode the description and display it
        in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description
        field in any application that uses this API to display the repository description on a webpage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryNameException; MaximumRepositoryNamesExceededException;
                RepositoryNamesRequiredException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_get_repositories(x_amz_target, request_options=request_options)
        )

    async def create_repository(
        self, x_amz_target: XAmzTargetCreateRepositoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a new, empty repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyInvalidIdException; EncryptionKeyInvalidUsageException;
                EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryDescriptionException; InvalidRepositoryNameException; InvalidSystemTagUsageException;
                InvalidTagsMapException; OperationNotAllowedException; RepositoryLimitExceededException;
                RepositoryNameExistsException; RepositoryNameRequiredException; TagPolicyException; TooManyTagsException
                ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_repository(x_amz_target, request_options=request_options))

    async def delete_repository(
        self, x_amz_target: XAmzTargetDeleteRepositoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a repository. If a specified repository was already deleted, a null repository ID is returned.
        Deleting a repository also deletes all associated objects and metadata. After a repository is deleted, all
        future push calls to the deleted repository fail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: EncryptionIntegrityChecksFailedException EncryptionKeyAccessDeniedException;
                EncryptionKeyDisabledException; EncryptionKeyNotFoundException; EncryptionKeyUnavailableException;
                InvalidRepositoryNameException; RepositoryNameRequiredException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_repository(x_amz_target, request_options=request_options))

    async def get_repository(
        self, x_amz_target: XAmzTargetGetRepositoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns information about a repository. The description field for a repository accepts all HTML characters
        and all valid Unicode characters. Applications that do not HTML-encode the description and display it in a
        webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description field in
        any application that uses this API to display the repository description on a webpage.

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
        return unwrap(await self._with_raw_response.get_repository(x_amz_target, request_options=request_options))

    async def list_repositories(
        self, x_amz_target: XAmzTargetListRepositoriesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Gets information about one or more repositories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidContinuationTokenException; InvalidOrderException; InvalidSortByException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_repositories(x_amz_target, request_options=request_options))

    async def list_repositories_for_approval_rule_template(
        self,
        x_amz_target: XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all repositories associated with the specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateDoesNotExistException; ApprovalRuleTemplateNameRequiredException;
                EncryptionKeyAccessDeniedException; EncryptionKeyDisabledException; EncryptionKeyNotFoundException;
                EncryptionKeyUnavailableException; InvalidApprovalRuleTemplateNameException;
                InvalidContinuationTokenException; InvalidMaxResultsException EncryptionIntegrityChecksFailedException
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_repositories_for_approval_rule_template(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncRepositoryWithRawResponse:
        return self._with_raw_response


class RepositoryWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def batch_get_repositories(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitRepositoryApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetRepositoriesErrorBody]:
        """Returns information about one or more repositories. The description field for a repository accepts all HTML
        characters and all valid Unicode characters. Applications that do not HTML-encode the description and display it
        in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description
        field in any application that uses this API to display the repository description on a webpage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetRepositories"),
            headers=[
                param[XAmzTargetAwsCodeCommitRepositoryApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_get_repositories_error_mapper,
            request_options=request_options,
        )

    def create_repository(
        self, x_amz_target: XAmzTargetCreateRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateRepositoryErrorBody]:
        """Creates a new, empty repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRepository"),
            headers=[
                param[XAmzTargetCreateRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_repository_error_mapper,
            request_options=request_options,
        )

    def delete_repository(
        self, x_amz_target: XAmzTargetDeleteRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRepositoryErrorBody]:
        """Deletes a repository. If a specified repository was already deleted, a null repository ID is returned.
        Deleting a repository also deletes all associated objects and metadata. After a repository is deleted, all
        future push calls to the deleted repository fail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRepository"),
            headers=[
                param[XAmzTargetDeleteRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_repository_error_mapper,
            request_options=request_options,
        )

    def get_repository(
        self, x_amz_target: XAmzTargetGetRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRepositoryErrorBody]:
        """Returns information about a repository. The description field for a repository accepts all HTML characters
        and all valid Unicode characters. Applications that do not HTML-encode the description and display it in a
        webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description field in
        any application that uses this API to display the repository description on a webpage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRepository"),
            headers=[
                param[XAmzTargetGetRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_repository_error_mapper,
            request_options=request_options,
        )

    def list_repositories(
        self, x_amz_target: XAmzTargetListRepositoriesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRepositoriesErrorBody]:
        """Gets information about one or more repositories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRepositories"),
            headers=[
                param[XAmzTargetListRepositoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_repositories_error_mapper,
            request_options=request_options,
        )

    def list_repositories_for_approval_rule_template(
        self,
        x_amz_target: XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRepositoriesForApprovalRuleTemplateErrorBody]:
        """Lists all repositories associated with the specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRepositoriesForApprovalRuleTemplate"),
            headers=[
                param[XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_repositories_for_approval_rule_template_error_mapper,
            request_options=request_options,
        )


class AsyncRepositoryWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def batch_get_repositories(
        self,
        x_amz_target: XAmzTargetAwsCodeCommitRepositoryApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchGetRepositoriesErrorBody]:
        """Returns information about one or more repositories. The description field for a repository accepts all HTML
        characters and all valid Unicode characters. Applications that do not HTML-encode the description and display it
        in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description
        field in any application that uses this API to display the repository description on a webpage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchGetRepositories"),
            headers=[
                param[XAmzTargetAwsCodeCommitRepositoryApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_get_repositories_error_mapper,
            request_options=request_options,
        )

    async def create_repository(
        self, x_amz_target: XAmzTargetCreateRepositoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateRepositoryErrorBody]:
        """Creates a new, empty repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateRepository"),
            headers=[
                param[XAmzTargetCreateRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_repository_error_mapper,
            request_options=request_options,
        )

    async def delete_repository(
        self, x_amz_target: XAmzTargetDeleteRepositoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteRepositoryErrorBody]:
        """Deletes a repository. If a specified repository was already deleted, a null repository ID is returned.
        Deleting a repository also deletes all associated objects and metadata. After a repository is deleted, all
        future push calls to the deleted repository fail.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteRepository"),
            headers=[
                param[XAmzTargetDeleteRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_repository_error_mapper,
            request_options=request_options,
        )

    async def get_repository(
        self, x_amz_target: XAmzTargetGetRepositoryOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetRepositoryErrorBody]:
        """Returns information about a repository. The description field for a repository accepts all HTML characters
        and all valid Unicode characters. Applications that do not HTML-encode the description and display it in a
        webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description field in
        any application that uses this API to display the repository description on a webpage.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetRepository"),
            headers=[
                param[XAmzTargetGetRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_repository_error_mapper,
            request_options=request_options,
        )

    async def list_repositories(
        self, x_amz_target: XAmzTargetListRepositoriesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRepositoriesErrorBody]:
        """Gets information about one or more repositories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRepositories"),
            headers=[
                param[XAmzTargetListRepositoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_repositories_error_mapper,
            request_options=request_options,
        )

    async def list_repositories_for_approval_rule_template(
        self,
        x_amz_target: XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListRepositoriesForApprovalRuleTemplateErrorBody]:
        """Lists all repositories associated with the specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRepositoriesForApprovalRuleTemplate"),
            headers=[
                param[XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_repositories_for_approval_rule_template_error_mapper,
            request_options=request_options,
        )
