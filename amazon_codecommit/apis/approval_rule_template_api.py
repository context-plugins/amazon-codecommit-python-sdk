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
from ..errors.associate_approval_rule_template_with_repository_error import (
    AssociateApprovalRuleTemplateWithRepositoryErrorBody,
    associate_approval_rule_template_with_repository_error_mapper,
)
from ..errors.batch_associate_approval_rule_template_with_repositories_error import (
    BatchAssociateApprovalRuleTemplateWithRepositoriesErrorBody,
    batch_associate_approval_rule_template_with_repositories_error_mapper,
)
from ..errors.batch_disassociate_approval_rule_template_from_repositories_error import (
    BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorBody,
    batch_disassociate_approval_rule_template_from_repositories_error_mapper,
)
from ..errors.create_approval_rule_template_error import (
    CreateApprovalRuleTemplateErrorBody,
    create_approval_rule_template_error_mapper,
)
from ..errors.delete_approval_rule_template_error import (
    DeleteApprovalRuleTemplateErrorBody,
    delete_approval_rule_template_error_mapper,
)
from ..errors.disassociate_approval_rule_template_from_repository_error import (
    DisassociateApprovalRuleTemplateFromRepositoryErrorBody,
    disassociate_approval_rule_template_from_repository_error_mapper,
)
from ..errors.get_approval_rule_template_error import (
    GetApprovalRuleTemplateErrorBody,
    get_approval_rule_template_error_mapper,
)
from ..errors.list_approval_rule_templates_error import (
    ListApprovalRuleTemplatesErrorBody,
    list_approval_rule_templates_error_mapper,
)
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_batch_associate_approval_rule_template_with_repositories import (
    XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr,
)
from ..models.enums.x_amz_target_batch_disassociate_approval_rule_template_from_repositories import (
    XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr,
)
from ..models.enums.x_amz_target_create_approval_rule_template import XAmzTargetCreateApprovalRuleTemplateOrStr
from ..models.enums.x_amz_target_delete_approval_rule_template import XAmzTargetDeleteApprovalRuleTemplateOrStr
from ..models.enums.x_amz_target_disassociate_approval_rule_template_from_repository import (
    XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr,
)
from ..models.enums.x_amz_target_get_approval_rule_template import XAmzTargetGetApprovalRuleTemplateOrStr
from ..models.enums.x_amz_target_list_approval_rule_templates import XAmzTargetListApprovalRuleTemplatesOrStr
from ..server.server import Server


class ApprovalRuleTemplateApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApprovalRuleTemplateApiWithRawResponse(client, server, auth)

    def associate_approval_rule_template_with_repository(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates an association between an approval rule template and a specified repository. Then, the next time a
        pull request is created in the repository where the destination reference (if specified) matches the destination
        reference (branch) for the pull request, an approval rule that matches the template conditions is automatically
        created for that pull request. If no destination references are specified in the template, an approval rule that
        matches the template contents is created for all pull requests in that repository.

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
                InvalidRepositoryNameException; MaximumRuleTemplatesAssociatedWithRepositoryException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.associate_approval_rule_template_with_repository(
                x_amz_target, request_options=request_options
            ),
        )

    def batch_associate_approval_rule_template_with_repositories(
        self,
        x_amz_target: XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an association between an approval rule template and one or more specified repositories.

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
                MaximumRepositoryNamesExceededException; RepositoryNamesRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_associate_approval_rule_template_with_repositories(
                x_amz_target, request_options=request_options
            ),
        )

    def batch_disassociate_approval_rule_template_from_repositories(
        self,
        x_amz_target: XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the association between an approval rule template and one or more specified repositories.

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
                MaximumRepositoryNamesExceededException; RepositoryNamesRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.batch_disassociate_approval_rule_template_from_repositories(
                x_amz_target, request_options=request_options
            ),
        )

    def create_approval_rule_template(
        self,
        x_amz_target: XAmzTargetCreateApprovalRuleTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a template for approval rules that can then be associated with one or more repositories in your
        Amazon Web Services account. When you associate a template with a repository, CodeCommit creates an approval
        rule that matches the conditions of the template for all pull requests that meet the conditions of the template.
        For more information, see AssociateApprovalRuleTemplateWithRepository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateContentRequiredException; ApprovalRuleTemplateNameAlreadyExistsException;
                ApprovalRuleTemplateNameRequiredException; InvalidApprovalRuleTemplateContentException;
                InvalidApprovalRuleTemplateDescriptionException; InvalidApprovalRuleTemplateNameException;
                NumberOfRuleTemplatesExceededException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_approval_rule_template(x_amz_target, request_options=request_options)
        )

    def delete_approval_rule_template(
        self,
        x_amz_target: XAmzTargetDeleteApprovalRuleTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specified approval rule template. Deleting a template does not remove approval rules on pull
        requests already created with the template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateInUseException; ApprovalRuleTemplateNameRequiredException;
                InvalidApprovalRuleTemplateNameException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_approval_rule_template(x_amz_target, request_options=request_options)
        )

    def disassociate_approval_rule_template_from_repository(
        self,
        x_amz_target: XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the association between a template and a repository so that approval rules based on the template are
        not automatically created when pull requests are created in the specified repository. This does not delete any
        approval rules previously created for pull requests through the template association.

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
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.disassociate_approval_rule_template_from_repository(
                x_amz_target, request_options=request_options
            ),
        )

    def get_approval_rule_template(
        self,
        x_amz_target: XAmzTargetGetApprovalRuleTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateDoesNotExistException; ApprovalRuleTemplateNameRequiredException;
                InvalidApprovalRuleTemplateNameException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_approval_rule_template(x_amz_target, request_options=request_options))

    def list_approval_rule_templates(
        self,
        x_amz_target: XAmzTargetListApprovalRuleTemplatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all approval rule templates in the specified Amazon Web Services Region in your Amazon Web Services
        account. If an Amazon Web Services Region is not specified, the Amazon Web Services Region where you are signed
        in is used.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidContinuationTokenException; InvalidMaxResultsException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_approval_rule_templates(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ApprovalRuleTemplateApiWithRawResponse:
        return self._with_raw_response


class AsyncApprovalRuleTemplateApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApprovalRuleTemplateApiWithRawResponse(client, server, auth)

    async def associate_approval_rule_template_with_repository(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates an association between an approval rule template and a specified repository. Then, the next time a
        pull request is created in the repository where the destination reference (if specified) matches the destination
        reference (branch) for the pull request, an approval rule that matches the template conditions is automatically
        created for that pull request. If no destination references are specified in the template, an approval rule that
        matches the template contents is created for all pull requests in that repository.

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
                InvalidRepositoryNameException; MaximumRuleTemplatesAssociatedWithRepositoryException;
                RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.associate_approval_rule_template_with_repository(
                x_amz_target, request_options=request_options
            ),
        )

    async def batch_associate_approval_rule_template_with_repositories(
        self,
        x_amz_target: XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an association between an approval rule template and one or more specified repositories.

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
                MaximumRepositoryNamesExceededException; RepositoryNamesRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_associate_approval_rule_template_with_repositories(
                x_amz_target, request_options=request_options
            ),
        )

    async def batch_disassociate_approval_rule_template_from_repositories(
        self,
        x_amz_target: XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the association between an approval rule template and one or more specified repositories.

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
                MaximumRepositoryNamesExceededException; RepositoryNamesRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.batch_disassociate_approval_rule_template_from_repositories(
                x_amz_target, request_options=request_options
            ),
        )

    async def create_approval_rule_template(
        self,
        x_amz_target: XAmzTargetCreateApprovalRuleTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a template for approval rules that can then be associated with one or more repositories in your
        Amazon Web Services account. When you associate a template with a repository, CodeCommit creates an approval
        rule that matches the conditions of the template for all pull requests that meet the conditions of the template.
        For more information, see AssociateApprovalRuleTemplateWithRepository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateContentRequiredException; ApprovalRuleTemplateNameAlreadyExistsException;
                ApprovalRuleTemplateNameRequiredException; InvalidApprovalRuleTemplateContentException;
                InvalidApprovalRuleTemplateDescriptionException; InvalidApprovalRuleTemplateNameException;
                NumberOfRuleTemplatesExceededException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_approval_rule_template(x_amz_target, request_options=request_options)
        )

    async def delete_approval_rule_template(
        self,
        x_amz_target: XAmzTargetDeleteApprovalRuleTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a specified approval rule template. Deleting a template does not remove approval rules on pull
        requests already created with the template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateInUseException; ApprovalRuleTemplateNameRequiredException;
                InvalidApprovalRuleTemplateNameException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_approval_rule_template(x_amz_target, request_options=request_options)
        )

    async def disassociate_approval_rule_template_from_repository(
        self,
        x_amz_target: XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes the association between a template and a repository so that approval rules based on the template are
        not automatically created when pull requests are created in the specified repository. This does not delete any
        approval rules previously created for pull requests through the template association.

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
                InvalidRepositoryNameException; RepositoryDoesNotExistException; RepositoryNameRequiredException
                EncryptionIntegrityChecksFailedException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_approval_rule_template_from_repository(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_approval_rule_template(
        self,
        x_amz_target: XAmzTargetGetApprovalRuleTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns information about a specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ApprovalRuleTemplateDoesNotExistException; ApprovalRuleTemplateNameRequiredException;
                InvalidApprovalRuleTemplateNameException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_approval_rule_template(x_amz_target, request_options=request_options)
        )

    async def list_approval_rule_templates(
        self,
        x_amz_target: XAmzTargetListApprovalRuleTemplatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all approval rule templates in the specified Amazon Web Services Region in your Amazon Web Services
        account. If an Amazon Web Services Region is not specified, the Amazon Web Services Region where you are signed
        in is used.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidContinuationTokenException; InvalidMaxResultsException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_approval_rule_templates(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncApprovalRuleTemplateApiWithRawResponse:
        return self._with_raw_response


class ApprovalRuleTemplateApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_approval_rule_template_with_repository(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateApprovalRuleTemplateWithRepositoryErrorBody]:
        """Creates an association between an approval rule template and a specified repository. Then, the next time a
        pull request is created in the repository where the destination reference (if specified) matches the destination
        reference (branch) for the pull request, an approval rule that matches the template conditions is automatically
        created for that pull request. If no destination references are specified in the template, an approval rule that
        matches the template contents is created for all pull requests in that repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateApprovalRuleTemplateWithRepository"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=associate_approval_rule_template_with_repository_error_mapper,
            request_options=request_options,
        )

    def batch_associate_approval_rule_template_with_repositories(
        self,
        x_amz_target: XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchAssociateApprovalRuleTemplateWithRepositoriesErrorBody]:
        """Creates an association between an approval rule template and one or more specified repositories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchAssociateApprovalRuleTemplateWithRepositories"),
            headers=[
                param[XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_associate_approval_rule_template_with_repositories_error_mapper,
            request_options=request_options,
        )

    def batch_disassociate_approval_rule_template_from_repositories(
        self,
        x_amz_target: XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorBody]:
        """Removes the association between an approval rule template and one or more specified repositories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchDisassociateApprovalRuleTemplateFromRepositories"),
            headers=[
                param[XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=batch_disassociate_approval_rule_template_from_repositories_error_mapper,
            request_options=request_options,
        )

    def create_approval_rule_template(
        self,
        x_amz_target: XAmzTargetCreateApprovalRuleTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateApprovalRuleTemplateErrorBody]:
        """Creates a template for approval rules that can then be associated with one or more repositories in your
        Amazon Web Services account. When you associate a template with a repository, CodeCommit creates an approval
        rule that matches the conditions of the template for all pull requests that meet the conditions of the template.
        For more information, see AssociateApprovalRuleTemplateWithRepository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateApprovalRuleTemplate"),
            headers=[
                param[XAmzTargetCreateApprovalRuleTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_approval_rule_template_error_mapper,
            request_options=request_options,
        )

    def delete_approval_rule_template(
        self,
        x_amz_target: XAmzTargetDeleteApprovalRuleTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApprovalRuleTemplateErrorBody]:
        """Deletes a specified approval rule template. Deleting a template does not remove approval rules on pull
        requests already created with the template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApprovalRuleTemplate"),
            headers=[
                param[XAmzTargetDeleteApprovalRuleTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_approval_rule_template_error_mapper,
            request_options=request_options,
        )

    def disassociate_approval_rule_template_from_repository(
        self,
        x_amz_target: XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateApprovalRuleTemplateFromRepositoryErrorBody]:
        """Removes the association between a template and a repository so that approval rules based on the template are
        not automatically created when pull requests are created in the specified repository. This does not delete any
        approval rules previously created for pull requests through the template association.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateApprovalRuleTemplateFromRepository"),
            headers=[
                param[XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=disassociate_approval_rule_template_from_repository_error_mapper,
            request_options=request_options,
        )

    def get_approval_rule_template(
        self,
        x_amz_target: XAmzTargetGetApprovalRuleTemplateOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApprovalRuleTemplateErrorBody]:
        """Returns information about a specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApprovalRuleTemplate"),
            headers=[
                param[XAmzTargetGetApprovalRuleTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_approval_rule_template_error_mapper,
            request_options=request_options,
        )

    def list_approval_rule_templates(
        self,
        x_amz_target: XAmzTargetListApprovalRuleTemplatesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApprovalRuleTemplatesErrorBody]:
        """Lists all approval rule templates in the specified Amazon Web Services Region in your Amazon Web Services
        account. If an Amazon Web Services Region is not specified, the Amazon Web Services Region where you are signed
        in is used.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApprovalRuleTemplates"),
            headers=[
                param[XAmzTargetListApprovalRuleTemplatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_approval_rule_templates_error_mapper,
            request_options=request_options,
        )


class AsyncApprovalRuleTemplateApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_approval_rule_template_with_repository(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AssociateApprovalRuleTemplateWithRepositoryErrorBody]:
        """Creates an association between an approval rule template and a specified repository. Then, the next time a
        pull request is created in the repository where the destination reference (if specified) matches the destination
        reference (branch) for the pull request, an approval rule that matches the template conditions is automatically
        created for that pull request. If no destination references are specified in the template, an approval rule that
        matches the template contents is created for all pull requests in that repository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AssociateApprovalRuleTemplateWithRepository"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=associate_approval_rule_template_with_repository_error_mapper,
            request_options=request_options,
        )

    async def batch_associate_approval_rule_template_with_repositories(
        self,
        x_amz_target: XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchAssociateApprovalRuleTemplateWithRepositoriesErrorBody]:
        """Creates an association between an approval rule template and one or more specified repositories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchAssociateApprovalRuleTemplateWithRepositories"),
            headers=[
                param[XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_associate_approval_rule_template_with_repositories_error_mapper,
            request_options=request_options,
        )

    async def batch_disassociate_approval_rule_template_from_repositories(
        self,
        x_amz_target: XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorBody]:
        """Removes the association between an approval rule template and one or more specified repositories.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#BatchDisassociateApprovalRuleTemplateFromRepositories"),
            headers=[
                param[XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=batch_disassociate_approval_rule_template_from_repositories_error_mapper,
            request_options=request_options,
        )

    async def create_approval_rule_template(
        self,
        x_amz_target: XAmzTargetCreateApprovalRuleTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateApprovalRuleTemplateErrorBody]:
        """Creates a template for approval rules that can then be associated with one or more repositories in your
        Amazon Web Services account. When you associate a template with a repository, CodeCommit creates an approval
        rule that matches the conditions of the template for all pull requests that meet the conditions of the template.
        For more information, see AssociateApprovalRuleTemplateWithRepository.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateApprovalRuleTemplate"),
            headers=[
                param[XAmzTargetCreateApprovalRuleTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_approval_rule_template_error_mapper,
            request_options=request_options,
        )

    async def delete_approval_rule_template(
        self,
        x_amz_target: XAmzTargetDeleteApprovalRuleTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApprovalRuleTemplateErrorBody]:
        """Deletes a specified approval rule template. Deleting a template does not remove approval rules on pull
        requests already created with the template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApprovalRuleTemplate"),
            headers=[
                param[XAmzTargetDeleteApprovalRuleTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_approval_rule_template_error_mapper,
            request_options=request_options,
        )

    async def disassociate_approval_rule_template_from_repository(
        self,
        x_amz_target: XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DisassociateApprovalRuleTemplateFromRepositoryErrorBody]:
        """Removes the association between a template and a repository so that approval rules based on the template are
        not automatically created when pull requests are created in the specified repository. This does not delete any
        approval rules previously created for pull requests through the template association.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DisassociateApprovalRuleTemplateFromRepository"),
            headers=[
                param[XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=disassociate_approval_rule_template_from_repository_error_mapper,
            request_options=request_options,
        )

    async def get_approval_rule_template(
        self,
        x_amz_target: XAmzTargetGetApprovalRuleTemplateOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApprovalRuleTemplateErrorBody]:
        """Returns information about a specified approval rule template.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApprovalRuleTemplate"),
            headers=[
                param[XAmzTargetGetApprovalRuleTemplateOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_approval_rule_template_error_mapper,
            request_options=request_options,
        )

    async def list_approval_rule_templates(
        self,
        x_amz_target: XAmzTargetListApprovalRuleTemplatesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApprovalRuleTemplatesErrorBody]:
        """Lists all approval rule templates in the specified Amazon Web Services Region in your Amazon Web Services
        account. If an Amazon Web Services Region is not specified, the Amazon Web Services Region where you are signed
        in is used.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApprovalRuleTemplates"),
            headers=[
                param[XAmzTargetListApprovalRuleTemplatesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_approval_rule_templates_error_mapper,
            request_options=request_options,
        )
