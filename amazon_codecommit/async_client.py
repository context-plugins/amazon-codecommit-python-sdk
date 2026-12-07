from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.approval_rule_template_api import AsyncApprovalRuleTemplateApi
from .apis.branch import AsyncBranch
from .apis.comment_api import AsyncCommentApi
from .apis.commit_api import AsyncCommitApi
from .apis.file_api import AsyncFileApi
from .apis.merge_conflict import AsyncMergeConflict
from .apis.operations import AsyncOperations
from .apis.pull_request_api import AsyncPullRequestApi
from .apis.repository import AsyncRepository
from .apis.repository_trigger_api import AsyncRepositoryTriggerApi
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonCodecommitClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)


class AsyncAmazonCodecommitClient(BaseAmazonCodecommitClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonCodecommitClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_CODECOMMIT_SIGV4", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def approval_rule_template_api(self) -> AsyncApprovalRuleTemplateApi:
        return AsyncApprovalRuleTemplateApi(self._raw_client, self._server, self._auth)

    @cached_property
    def branch(self) -> AsyncBranch:
        return AsyncBranch(self._raw_client, self._server, self._auth)

    @cached_property
    def comment_api(self) -> AsyncCommentApi:
        return AsyncCommentApi(self._raw_client, self._server, self._auth)

    @cached_property
    def commit_api(self) -> AsyncCommitApi:
        return AsyncCommitApi(self._raw_client, self._server, self._auth)

    @cached_property
    def file_api(self) -> AsyncFileApi:
        return AsyncFileApi(self._raw_client, self._server, self._auth)

    @cached_property
    def merge_conflict(self) -> AsyncMergeConflict:
        return AsyncMergeConflict(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def pull_request_api(self) -> AsyncPullRequestApi:
        return AsyncPullRequestApi(self._raw_client, self._server, self._auth)

    @cached_property
    def repository(self) -> AsyncRepository:
        return AsyncRepository(self._raw_client, self._server, self._auth)

    @cached_property
    def repository_trigger_api(self) -> AsyncRepositoryTriggerApi:
        return AsyncRepositoryTriggerApi(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonCodecommitClient
