# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonCodecommitClient](amazon_codecommit/client.py)

## ApprovalRuleTemplateApi

> Source: [ApprovalRuleTemplateApi](amazon_codecommit/apis/approval_rule_template_api.py)

<details>
<summary><code>def associate_approval_rule_template_with_repository(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an association between an approval rule template and a specified repository. Then, the next time a pull request is created in the repository where the destination reference (if specified) matches the destination reference (branch) for the pull request, an approval rule that matches the template conditions is automatically created for that pull request. If no destination references are specified in the template, an approval rule that matches the template contents is created for all pull requests in that repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.approval_rule_template_api.associate_approval_rule_template_with_repository(
        XAmzTarget.CODE_COMMIT_20150413_ASSOCIATE_APPROVAL_RULE_TEMPLATE_WITH_REPOSITORY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateApprovalRuleTemplateWithRepositoryErrorBody
```

**Async**

```python
try:
    await async_client.approval_rule_template_api.associate_approval_rule_template_with_repository(
        XAmzTarget.CODE_COMMIT_20150413_ASSOCIATE_APPROVAL_RULE_TEMPLATE_WITH_REPOSITORY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AssociateApprovalRuleTemplateWithRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_codecommit/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[AssociateApprovalRuleTemplateWithRepositoryErrorBody](amazon_codecommit/errors/associate_approval_rule_template_with_repository_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_associate_approval_rule_template_with_repositories(x_amz_target: XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an association between an approval rule template and one or more specified repositories.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.approval_rule_template_api.batch_associate_approval_rule_template_with_repositories(
        XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositories.CODE_COMMIT_20150413_BATCH_ASSOCIATE_APPROVAL_RULE_TEMPLATE_WITH_REPOSITORIES,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchAssociateApprovalRuleTemplateWithRepositoriesErrorBody
```

**Async**

```python
try:
    await async_client.approval_rule_template_api.batch_associate_approval_rule_template_with_repositories(
        XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositories.CODE_COMMIT_20150413_BATCH_ASSOCIATE_APPROVAL_RULE_TEMPLATE_WITH_REPOSITORIES,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchAssociateApprovalRuleTemplateWithRepositoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr](amazon_codecommit/models/enums/x_amz_target_batch_associate_approval_rule_template_with_repositories.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[BatchAssociateApprovalRuleTemplateWithRepositoriesErrorBody](amazon_codecommit/errors/batch_associate_approval_rule_template_with_repositories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_disassociate_approval_rule_template_from_repositories(x_amz_target: XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the association between an approval rule template and one or more specified repositories.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.approval_rule_template_api.batch_disassociate_approval_rule_template_from_repositories(
        XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositories.CODE_COMMIT_20150413_BATCH_DISASSOCIATE_APPROVAL_RULE_TEMPLATE_FROM_REPOSITORIES,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorBody
```

**Async**

```python
try:
    await async_client.approval_rule_template_api.batch_disassociate_approval_rule_template_from_repositories(
        XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositories.CODE_COMMIT_20150413_BATCH_DISASSOCIATE_APPROVAL_RULE_TEMPLATE_FROM_REPOSITORIES,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr](amazon_codecommit/models/enums/x_amz_target_batch_disassociate_approval_rule_template_from_repositories.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorBody](amazon_codecommit/errors/batch_disassociate_approval_rule_template_from_repositories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_approval_rule_template(x_amz_target: XAmzTargetCreateApprovalRuleTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a template for approval rules that can then be associated with one or more repositories in your Amazon Web Services account. When you associate a template with a repository, CodeCommit creates an approval rule that matches the conditions of the template for all pull requests that meet the conditions of the template. For more information, see AssociateApprovalRuleTemplateWithRepository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.approval_rule_template_api.create_approval_rule_template(
        XAmzTargetCreateApprovalRuleTemplate.CODE_COMMIT_20150413_CREATE_APPROVAL_RULE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApprovalRuleTemplateErrorBody
```

**Async**

```python
try:
    await async_client.approval_rule_template_api.create_approval_rule_template(
        XAmzTargetCreateApprovalRuleTemplate.CODE_COMMIT_20150413_CREATE_APPROVAL_RULE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApprovalRuleTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateApprovalRuleTemplateOrStr](amazon_codecommit/models/enums/x_amz_target_create_approval_rule_template.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[CreateApprovalRuleTemplateErrorBody](amazon_codecommit/errors/create_approval_rule_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_approval_rule_template(x_amz_target: XAmzTargetDeleteApprovalRuleTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified approval rule template. Deleting a template does not remove approval rules on pull requests already created with the template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.approval_rule_template_api.delete_approval_rule_template(
        XAmzTargetDeleteApprovalRuleTemplate.CODE_COMMIT_20150413_DELETE_APPROVAL_RULE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApprovalRuleTemplateErrorBody
```

**Async**

```python
try:
    await async_client.approval_rule_template_api.delete_approval_rule_template(
        XAmzTargetDeleteApprovalRuleTemplate.CODE_COMMIT_20150413_DELETE_APPROVAL_RULE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApprovalRuleTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteApprovalRuleTemplateOrStr](amazon_codecommit/models/enums/x_amz_target_delete_approval_rule_template.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[DeleteApprovalRuleTemplateErrorBody](amazon_codecommit/errors/delete_approval_rule_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_approval_rule_template_from_repository(x_amz_target: XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the association between a template and a repository so that approval rules based on the template are not automatically created when pull requests are created in the specified repository. This does not delete any approval rules previously created for pull requests through the template association.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.approval_rule_template_api.disassociate_approval_rule_template_from_repository(
        XAmzTargetDisassociateApprovalRuleTemplateFromRepository.CODE_COMMIT_20150413_DISASSOCIATE_APPROVAL_RULE_TEMPLATE_FROM_REPOSITORY,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateApprovalRuleTemplateFromRepositoryErrorBody
```

**Async**

```python
try:
    await async_client.approval_rule_template_api.disassociate_approval_rule_template_from_repository(
        XAmzTargetDisassociateApprovalRuleTemplateFromRepository.CODE_COMMIT_20150413_DISASSOCIATE_APPROVAL_RULE_TEMPLATE_FROM_REPOSITORY,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DisassociateApprovalRuleTemplateFromRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr](amazon_codecommit/models/enums/x_amz_target_disassociate_approval_rule_template_from_repository.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[DisassociateApprovalRuleTemplateFromRepositoryErrorBody](amazon_codecommit/errors/disassociate_approval_rule_template_from_repository_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_approval_rule_template(x_amz_target: XAmzTargetGetApprovalRuleTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specified approval rule template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.approval_rule_template_api.get_approval_rule_template(
        XAmzTargetGetApprovalRuleTemplate.CODE_COMMIT_20150413_GET_APPROVAL_RULE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApprovalRuleTemplateErrorBody
```

**Async**

```python
try:
    await async_client.approval_rule_template_api.get_approval_rule_template(
        XAmzTargetGetApprovalRuleTemplate.CODE_COMMIT_20150413_GET_APPROVAL_RULE_TEMPLATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApprovalRuleTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetApprovalRuleTemplateOrStr](amazon_codecommit/models/enums/x_amz_target_get_approval_rule_template.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetApprovalRuleTemplateErrorBody](amazon_codecommit/errors/get_approval_rule_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_approval_rule_templates(x_amz_target: XAmzTargetListApprovalRuleTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all approval rule templates in the specified Amazon Web Services Region in your Amazon Web Services account. If an Amazon Web Services Region is not specified, the Amazon Web Services Region where you are signed in is used.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.approval_rule_template_api.list_approval_rule_templates(
        XAmzTargetListApprovalRuleTemplates.CODE_COMMIT_20150413_LIST_APPROVAL_RULE_TEMPLATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApprovalRuleTemplatesErrorBody
```

**Async**

```python
try:
    await async_client.approval_rule_template_api.list_approval_rule_templates(
        XAmzTargetListApprovalRuleTemplates.CODE_COMMIT_20150413_LIST_APPROVAL_RULE_TEMPLATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApprovalRuleTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApprovalRuleTemplatesOrStr](amazon_codecommit/models/enums/x_amz_target_list_approval_rule_templates.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[ListApprovalRuleTemplatesErrorBody](amazon_codecommit/errors/list_approval_rule_templates_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Branch

> Source: [Branch](amazon_codecommit/apis/branch.py)

<details>
<summary><code>def create_branch(x_amz_target: XAmzTargetAwsCodeCommitBranchApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a branch in a repository and points the branch to a commit. Calling the create branch operation does not set a repository's default branch. To do this, call the update default branch operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.branch.create_branch(XAmzTargetAwsCodeCommitBranchApi.CODE_COMMIT_20150413_CREATE_BRANCH)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBranchErrorBody
```

**Async**

```python
try:
    await async_client.branch.create_branch(XAmzTargetAwsCodeCommitBranchApi.CODE_COMMIT_20150413_CREATE_BRANCH)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateBranchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCodeCommitBranchApiOrStr](amazon_codecommit/models/enums/x_amz_target_aws_code_commit_branch_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[CreateBranchErrorBody](amazon_codecommit/errors/create_branch_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_branch(x_amz_target: XAmzTargetDeleteBranchOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a branch from a repository, unless that branch is the default branch for the repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.branch.delete_branch(XAmzTargetDeleteBranch.CODE_COMMIT_20150413_DELETE_BRANCH)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBranchErrorBody
```

**Async**

```python
try:
    await async_client.branch.delete_branch(XAmzTargetDeleteBranch.CODE_COMMIT_20150413_DELETE_BRANCH)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteBranchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteBranchOrStr](amazon_codecommit/models/enums/x_amz_target_delete_branch.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[DeleteBranchErrorBody](amazon_codecommit/errors/delete_branch_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_branch(x_amz_target: XAmzTargetGetBranchOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a repository branch, including its name and the last commit ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.branch.get_branch(XAmzTargetGetBranch.CODE_COMMIT_20150413_GET_BRANCH)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBranchErrorBody
```

**Async**

```python
try:
    await async_client.branch.get_branch(XAmzTargetGetBranch.CODE_COMMIT_20150413_GET_BRANCH)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBranchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBranchOrStr](amazon_codecommit/models/enums/x_amz_target_get_branch.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetBranchErrorBody](amazon_codecommit/errors/get_branch_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CommentApi

> Source: [CommentApi](amazon_codecommit/apis/comment_api.py)

<details>
<summary><code>def get_comment(x_amz_target: XAmzTargetAwsCodeCommitCommentApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the content of a comment made on a change, file, or commit in a repository. Reaction counts might include numbers from user identities who were deleted after the reaction was made. For a count of reactions from active identities, use GetCommentReactions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.comment_api.get_comment(XAmzTargetAwsCodeCommitCommentApi.CODE_COMMIT_20150413_GET_COMMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCommentErrorBody
```

**Async**

```python
try:
    await async_client.comment_api.get_comment(XAmzTargetAwsCodeCommitCommentApi.CODE_COMMIT_20150413_GET_COMMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCommentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCodeCommitCommentApiOrStr](amazon_codecommit/models/enums/x_amz_target_aws_code_commit_comment_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetCommentErrorBody](amazon_codecommit/errors/get_comment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_comments_for_compared_commit(x_amz_target: XAmzTargetGetCommentsForComparedCommitOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about comments made on the comparison between two commits. Reaction counts might include numbers from user identities who were deleted after the reaction was made. For a count of reactions from active identities, use GetCommentReactions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.comment_api.get_comments_for_compared_commit(
        XAmzTargetGetCommentsForComparedCommit.CODE_COMMIT_20150413_GET_COMMENTS_FOR_COMPARED_COMMIT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCommentsForComparedCommitErrorBody
```

**Async**

```python
try:
    await async_client.comment_api.get_comments_for_compared_commit(
        XAmzTargetGetCommentsForComparedCommit.CODE_COMMIT_20150413_GET_COMMENTS_FOR_COMPARED_COMMIT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCommentsForComparedCommitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCommentsForComparedCommitOrStr](amazon_codecommit/models/enums/x_amz_target_get_comments_for_compared_commit.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetCommentsForComparedCommitErrorBody](amazon_codecommit/errors/get_comments_for_compared_commit_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_comments_for_pull_request(x_amz_target: XAmzTargetGetCommentsForPullRequestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns comments made on a pull request. Reaction counts might include numbers from user identities who were deleted after the reaction was made. For a count of reactions from active identities, use GetCommentReactions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.comment_api.get_comments_for_pull_request(
        XAmzTargetGetCommentsForPullRequest.CODE_COMMIT_20150413_GET_COMMENTS_FOR_PULL_REQUEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCommentsForPullRequestErrorBody
```

**Async**

```python
try:
    await async_client.comment_api.get_comments_for_pull_request(
        XAmzTargetGetCommentsForPullRequest.CODE_COMMIT_20150413_GET_COMMENTS_FOR_PULL_REQUEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCommentsForPullRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCommentsForPullRequestOrStr](amazon_codecommit/models/enums/x_amz_target_get_comments_for_pull_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetCommentsForPullRequestErrorBody](amazon_codecommit/errors/get_comments_for_pull_request_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_comment(x_amz_target: XAmzTargetUpdateCommentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces the contents of a comment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.comment_api.update_comment(XAmzTargetUpdateComment.CODE_COMMIT_20150413_UPDATE_COMMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCommentErrorBody
```

**Async**

```python
try:
    await async_client.comment_api.update_comment(XAmzTargetUpdateComment.CODE_COMMIT_20150413_UPDATE_COMMENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateCommentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateCommentOrStr](amazon_codecommit/models/enums/x_amz_target_update_comment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdateCommentErrorBody](amazon_codecommit/errors/update_comment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## CommitApi

> Source: [CommitApi](amazon_codecommit/apis/commit_api.py)

<details>
<summary><code>def batch_get_commits(x_amz_target: XAmzTargetAwsCodeCommitCommitApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the contents of one or more commits in a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.commit_api.batch_get_commits(XAmzTargetAwsCodeCommitCommitApi.CODE_COMMIT_20150413_BATCH_GET_COMMITS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetCommitsErrorBody
```

**Async**

```python
try:
    await async_client.commit_api.batch_get_commits(
        XAmzTargetAwsCodeCommitCommitApi.CODE_COMMIT_20150413_BATCH_GET_COMMITS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetCommitsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCodeCommitCommitApiOrStr](amazon_codecommit/models/enums/x_amz_target_aws_code_commit_commit_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[BatchGetCommitsErrorBody](amazon_codecommit/errors/batch_get_commits_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_commit(x_amz_target: XAmzTargetCreateCommitOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a commit for a repository on the tip of a specified branch.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.commit_api.create_commit(XAmzTargetCreateCommit.CODE_COMMIT_20150413_CREATE_COMMIT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCommitErrorBody
```

**Async**

```python
try:
    await async_client.commit_api.create_commit(XAmzTargetCreateCommit.CODE_COMMIT_20150413_CREATE_COMMIT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateCommitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateCommitOrStr](amazon_codecommit/models/enums/x_amz_target_create_commit.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[CreateCommitErrorBody](amazon_codecommit/errors/create_commit_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_commit(x_amz_target: XAmzTargetGetCommitOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a commit, including commit message and committer information.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.commit_api.get_commit(XAmzTargetGetCommit.CODE_COMMIT_20150413_GET_COMMIT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCommitErrorBody
```

**Async**

```python
try:
    await async_client.commit_api.get_commit(XAmzTargetGetCommit.CODE_COMMIT_20150413_GET_COMMIT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCommitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCommitOrStr](amazon_codecommit/models/enums/x_amz_target_get_commit.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetCommitErrorBody](amazon_codecommit/errors/get_commit_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## FileApi

> Source: [FileApi](amazon_codecommit/apis/file_api.py)

<details>
<summary><code>def delete_file(x_amz_target: XAmzTargetAwsCodeCommitFileApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a specified file from a specified branch. A commit is created on the branch that contains the revision. The file still exists in the commits earlier to the commit that contains the deletion.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.file_api.delete_file(XAmzTargetAwsCodeCommitFileApi.CODE_COMMIT_20150413_DELETE_FILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFileErrorBody
```

**Async**

```python
try:
    await async_client.file_api.delete_file(XAmzTargetAwsCodeCommitFileApi.CODE_COMMIT_20150413_DELETE_FILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCodeCommitFileApiOrStr](amazon_codecommit/models/enums/x_amz_target_aws_code_commit_file_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[DeleteFileErrorBody](amazon_codecommit/errors/delete_file_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_file(x_amz_target: XAmzTargetGetFileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the base-64 encoded contents of a specified file and its metadata.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.file_api.get_file(XAmzTargetGetFile.CODE_COMMIT_20150413_GET_FILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFileErrorBody
```

**Async**

```python
try:
    await async_client.file_api.get_file(XAmzTargetGetFile.CODE_COMMIT_20150413_GET_FILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetFileOrStr](amazon_codecommit/models/enums/x_amz_target_get_file.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetFileErrorBody](amazon_codecommit/errors/get_file_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_file(x_amz_target: XAmzTargetPutFileOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates a file in a branch in an CodeCommit repository, and generates a commit for the addition in the specified branch.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.file_api.put_file(XAmzTargetPutFile.CODE_COMMIT_20150413_PUT_FILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutFileErrorBody
```

**Async**

```python
try:
    await async_client.file_api.put_file(XAmzTargetPutFile.CODE_COMMIT_20150413_PUT_FILE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutFileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutFileOrStr](amazon_codecommit/models/enums/x_amz_target_put_file.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[PutFileErrorBody](amazon_codecommit/errors/put_file_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MergeConflict

> Source: [MergeConflict](amazon_codecommit/apis/merge_conflict.py)

<details>
<summary><code>def batch_describe_merge_conflicts(x_amz_target: XAmzTargetAwsCodeCommitMergeConflictApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using the squash or three-way merge strategy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.merge_conflict.batch_describe_merge_conflicts(
        XAmzTargetAwsCodeCommitMergeConflictApi.CODE_COMMIT_20150413_BATCH_DESCRIBE_MERGE_CONFLICTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDescribeMergeConflictsErrorBody
```

**Async**

```python
try:
    await async_client.merge_conflict.batch_describe_merge_conflicts(
        XAmzTargetAwsCodeCommitMergeConflictApi.CODE_COMMIT_20150413_BATCH_DESCRIBE_MERGE_CONFLICTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchDescribeMergeConflictsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCodeCommitMergeConflictApiOrStr](amazon_codecommit/models/enums/x_amz_target_aws_code_commit_merge_conflict_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[BatchDescribeMergeConflictsErrorBody](amazon_codecommit/errors/batch_describe_merge_conflicts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_merge_conflicts(x_amz_target: XAmzTargetDescribeMergeConflictsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about one or more merge conflicts in the attempted merge of two commit specifiers using the squash or three-way merge strategy. If the merge option for the attempted merge is specified as FAST_FORWARD_MERGE, an exception is thrown.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.merge_conflict.describe_merge_conflicts(
        XAmzTargetDescribeMergeConflicts.CODE_COMMIT_20150413_DESCRIBE_MERGE_CONFLICTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeMergeConflictsErrorBody
```

**Async**

```python
try:
    await async_client.merge_conflict.describe_merge_conflicts(
        XAmzTargetDescribeMergeConflicts.CODE_COMMIT_20150413_DESCRIBE_MERGE_CONFLICTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeMergeConflictsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeMergeConflictsOrStr](amazon_codecommit/models/enums/x_amz_target_describe_merge_conflicts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[DescribeMergeConflictsErrorBody](amazon_codecommit/errors/describe_merge_conflicts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_merge_conflicts(x_amz_target: XAmzTargetGetMergeConflictsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about merge conflicts between the before and after commit IDs for a pull request in a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.merge_conflict.get_merge_conflicts(XAmzTargetGetMergeConflicts.CODE_COMMIT_20150413_GET_MERGE_CONFLICTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMergeConflictsErrorBody
```

**Async**

```python
try:
    await async_client.merge_conflict.get_merge_conflicts(
        XAmzTargetGetMergeConflicts.CODE_COMMIT_20150413_GET_MERGE_CONFLICTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMergeConflictsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetMergeConflictsOrStr](amazon_codecommit/models/enums/x_amz_target_get_merge_conflicts.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetMergeConflictsErrorBody](amazon_codecommit/errors/get_merge_conflicts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_codecommit/apis/operations.py)

<details>
<summary><code>def create_pull_request_approval_rule(x_amz_target: XAmzTargetCreatePullRequestApprovalRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an approval rule for a pull request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.create_pull_request_approval_rule(
        XAmzTargetCreatePullRequestApprovalRule.CODE_COMMIT_20150413_CREATE_PULL_REQUEST_APPROVAL_RULE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePullRequestApprovalRuleErrorBody
```

**Async**

```python
try:
    await async_client.operations.create_pull_request_approval_rule(
        XAmzTargetCreatePullRequestApprovalRule.CODE_COMMIT_20150413_CREATE_PULL_REQUEST_APPROVAL_RULE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePullRequestApprovalRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePullRequestApprovalRuleOrStr](amazon_codecommit/models/enums/x_amz_target_create_pull_request_approval_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[CreatePullRequestApprovalRuleErrorBody](amazon_codecommit/errors/create_pull_request_approval_rule_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_unreferenced_merge_commit(x_amz_target: XAmzTargetCreateUnreferencedMergeCommitOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an unreferenced commit that represents the result of merging two branches using a specified merge strategy. This can help you determine the outcome of a potential merge. This API cannot be used with the fast-forward merge strategy because that strategy does not create a merge commit. This unreferenced merge commit can only be accessed using the GetCommit API or through git commands such as git fetch. To retrieve this commit, you must specify its commit ID or otherwise reference it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.create_unreferenced_merge_commit(
        XAmzTargetCreateUnreferencedMergeCommit.CODE_COMMIT_20150413_CREATE_UNREFERENCED_MERGE_COMMIT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateUnreferencedMergeCommitErrorBody
```

**Async**

```python
try:
    await async_client.operations.create_unreferenced_merge_commit(
        XAmzTargetCreateUnreferencedMergeCommit.CODE_COMMIT_20150413_CREATE_UNREFERENCED_MERGE_COMMIT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateUnreferencedMergeCommitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateUnreferencedMergeCommitOrStr](amazon_codecommit/models/enums/x_amz_target_create_unreferenced_merge_commit.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[CreateUnreferencedMergeCommitErrorBody](amazon_codecommit/errors/create_unreferenced_merge_commit_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_comment_content(x_amz_target: XAmzTargetDeleteCommentContentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the content of a comment made on a change, file, or commit in a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.delete_comment_content(XAmzTargetDeleteCommentContent.CODE_COMMIT_20150413_DELETE_COMMENT_CONTENT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCommentContentErrorBody
```

**Async**

```python
try:
    await async_client.operations.delete_comment_content(
        XAmzTargetDeleteCommentContent.CODE_COMMIT_20150413_DELETE_COMMENT_CONTENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteCommentContentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteCommentContentOrStr](amazon_codecommit/models/enums/x_amz_target_delete_comment_content.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[DeleteCommentContentErrorBody](amazon_codecommit/errors/delete_comment_content_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_pull_request_approval_rule(x_amz_target: XAmzTargetDeletePullRequestApprovalRuleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an approval rule from a specified pull request. Approval rules can be deleted from a pull request only if the pull request is open, and if the approval rule was created specifically for a pull request and not generated from an approval rule template associated with the repository where the pull request was created. You cannot delete an approval rule from a merged or closed pull request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.delete_pull_request_approval_rule(
        XAmzTargetDeletePullRequestApprovalRule.CODE_COMMIT_20150413_DELETE_PULL_REQUEST_APPROVAL_RULE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePullRequestApprovalRuleErrorBody
```

**Async**

```python
try:
    await async_client.operations.delete_pull_request_approval_rule(
        XAmzTargetDeletePullRequestApprovalRule.CODE_COMMIT_20150413_DELETE_PULL_REQUEST_APPROVAL_RULE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePullRequestApprovalRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeletePullRequestApprovalRuleOrStr](amazon_codecommit/models/enums/x_amz_target_delete_pull_request_approval_rule.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[DeletePullRequestApprovalRuleErrorBody](amazon_codecommit/errors/delete_pull_request_approval_rule_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_pull_request_events(x_amz_target: XAmzTargetDescribePullRequestEventsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about one or more pull request events.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.describe_pull_request_events(
        XAmzTargetDescribePullRequestEvents.CODE_COMMIT_20150413_DESCRIBE_PULL_REQUEST_EVENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePullRequestEventsErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_pull_request_events(
        XAmzTargetDescribePullRequestEvents.CODE_COMMIT_20150413_DESCRIBE_PULL_REQUEST_EVENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePullRequestEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePullRequestEventsOrStr](amazon_codecommit/models/enums/x_amz_target_describe_pull_request_events.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[DescribePullRequestEventsErrorBody](amazon_codecommit/errors/describe_pull_request_events_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def evaluate_pull_request_approval_rules(x_amz_target: XAmzTargetAwsCodeCommitOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Evaluates whether a pull request has met all the conditions specified in its associated approval rules.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.evaluate_pull_request_approval_rules(
        XAmzTargetAwsCodeCommitOperationsApi.CODE_COMMIT_20150413_EVALUATE_PULL_REQUEST_APPROVAL_RULES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EvaluatePullRequestApprovalRulesErrorBody
```

**Async**

```python
try:
    await async_client.operations.evaluate_pull_request_approval_rules(
        XAmzTargetAwsCodeCommitOperationsApi.CODE_COMMIT_20150413_EVALUATE_PULL_REQUEST_APPROVAL_RULES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type EvaluatePullRequestApprovalRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCodeCommitOperationsApiOrStr](amazon_codecommit/models/enums/x_amz_target_aws_code_commit_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[EvaluatePullRequestApprovalRulesErrorBody](amazon_codecommit/errors/evaluate_pull_request_approval_rules_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_blob(x_amz_target: XAmzTargetGetBlobOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the base-64 encoded content of an individual blob in a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_blob(XAmzTargetGetBlob.CODE_COMMIT_20150413_GET_BLOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBlobErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_blob(XAmzTargetGetBlob.CODE_COMMIT_20150413_GET_BLOB)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBlobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBlobOrStr](amazon_codecommit/models/enums/x_amz_target_get_blob.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetBlobErrorBody](amazon_codecommit/errors/get_blob_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_blob_differences(x_amz_target: XAmzTargetGetBlobDifferencesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a structured, line-level diff between two blob versions in a repository. The diff is returned as an ordered list of hunks, where each hunk represents a contiguous run of changed lines together with any surrounding unchanged context lines. Results are paginated. Use MaxResults and NextToken to retrieve additional pages. For the typical usage workflow, see GetDifferences.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_blob_differences(XAmzTargetGetBlobDifferences.CODE_COMMIT_20150413_GET_BLOB_DIFFERENCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBlobDifferencesErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_blob_differences(
        XAmzTargetGetBlobDifferences.CODE_COMMIT_20150413_GET_BLOB_DIFFERENCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBlobDifferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBlobDifferencesOrStr](amazon_codecommit/models/enums/x_amz_target_get_blob_differences.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetBlobDifferencesErrorBody](amazon_codecommit/errors/get_blob_differences_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_comment_reactions(x_amz_target: XAmzTargetGetCommentReactionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about reactions to a specified comment ID. Reactions from users who have been deleted will not be included in the count.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_comment_reactions(XAmzTargetGetCommentReactions.CODE_COMMIT_20150413_GET_COMMENT_REACTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCommentReactionsErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_comment_reactions(
        XAmzTargetGetCommentReactions.CODE_COMMIT_20150413_GET_COMMENT_REACTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetCommentReactionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetCommentReactionsOrStr](amazon_codecommit/models/enums/x_amz_target_get_comment_reactions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetCommentReactionsErrorBody](amazon_codecommit/errors/get_comment_reactions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_differences(x_amz_target: XAmzTargetGetDifferencesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the differences in a valid commit specifier (such as a branch, tag, HEAD, commit ID, or other fully qualified reference). Results can be limited to a specified path. For line-level diff details, pass the beforeBlob.blobId and afterBlob.blobId values from a Difference object to GetBlobDifferences.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_differences(XAmzTargetGetDifferences.CODE_COMMIT_20150413_GET_DIFFERENCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDifferencesErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_differences(XAmzTargetGetDifferences.CODE_COMMIT_20150413_GET_DIFFERENCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDifferencesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetDifferencesOrStr](amazon_codecommit/models/enums/x_amz_target_get_differences.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetDifferencesErrorBody](amazon_codecommit/errors/get_differences_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_folder(x_amz_target: XAmzTargetGetFolderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the contents of a specified folder in a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_folder(XAmzTargetGetFolder.CODE_COMMIT_20150413_GET_FOLDER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFolderErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_folder(XAmzTargetGetFolder.CODE_COMMIT_20150413_GET_FOLDER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetFolderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetFolderOrStr](amazon_codecommit/models/enums/x_amz_target_get_folder.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetFolderErrorBody](amazon_codecommit/errors/get_folder_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_merge_commit(x_amz_target: XAmzTargetGetMergeCommitOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a specified merge commit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_merge_commit(XAmzTargetGetMergeCommit.CODE_COMMIT_20150413_GET_MERGE_COMMIT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMergeCommitErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_merge_commit(XAmzTargetGetMergeCommit.CODE_COMMIT_20150413_GET_MERGE_COMMIT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMergeCommitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetMergeCommitOrStr](amazon_codecommit/models/enums/x_amz_target_get_merge_commit.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetMergeCommitErrorBody](amazon_codecommit/errors/get_merge_commit_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_merge_options(x_amz_target: XAmzTargetGetMergeOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about the merge options available for merging two specified branches. For details about why a merge option is not available, use GetMergeConflicts or DescribeMergeConflicts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_merge_options(XAmzTargetGetMergeOptions.CODE_COMMIT_20150413_GET_MERGE_OPTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMergeOptionsErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_merge_options(XAmzTargetGetMergeOptions.CODE_COMMIT_20150413_GET_MERGE_OPTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetMergeOptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetMergeOptionsOrStr](amazon_codecommit/models/enums/x_amz_target_get_merge_options.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetMergeOptionsErrorBody](amazon_codecommit/errors/get_merge_options_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pull_request_approval_states(x_amz_target: XAmzTargetGetPullRequestApprovalStatesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about the approval states for a specified pull request. Approval states only apply to pull requests that have one or more approval rules applied to them.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_pull_request_approval_states(
        XAmzTargetGetPullRequestApprovalStates.CODE_COMMIT_20150413_GET_PULL_REQUEST_APPROVAL_STATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPullRequestApprovalStatesErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_pull_request_approval_states(
        XAmzTargetGetPullRequestApprovalStates.CODE_COMMIT_20150413_GET_PULL_REQUEST_APPROVAL_STATES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPullRequestApprovalStatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPullRequestApprovalStatesOrStr](amazon_codecommit/models/enums/x_amz_target_get_pull_request_approval_states.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetPullRequestApprovalStatesErrorBody](amazon_codecommit/errors/get_pull_request_approval_states_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pull_request_override_state(x_amz_target: XAmzTargetGetPullRequestOverrideStateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about whether approval rules have been set aside (overridden) for a pull request, and if so, the Amazon Resource Name (ARN) of the user or identity that overrode the rules and their requirements for the pull request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_pull_request_override_state(
        XAmzTargetGetPullRequestOverrideState.CODE_COMMIT_20150413_GET_PULL_REQUEST_OVERRIDE_STATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPullRequestOverrideStateErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_pull_request_override_state(
        XAmzTargetGetPullRequestOverrideState.CODE_COMMIT_20150413_GET_PULL_REQUEST_OVERRIDE_STATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPullRequestOverrideStateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPullRequestOverrideStateOrStr](amazon_codecommit/models/enums/x_amz_target_get_pull_request_override_state.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetPullRequestOverrideStateErrorBody](amazon_codecommit/errors/get_pull_request_override_state_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_associated_approval_rule_templates_for_repository(x_amz_target: XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all approval rule templates that are associated with a specified repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_associated_approval_rule_templates_for_repository(
        XAmzTargetListAssociatedApprovalRuleTemplatesForRepository.CODE_COMMIT_20150413_LIST_ASSOCIATED_APPROVAL_RULE_TEMPLATES_FOR_REPOSITORY,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssociatedApprovalRuleTemplatesForRepositoryErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_associated_approval_rule_templates_for_repository(
        XAmzTargetListAssociatedApprovalRuleTemplatesForRepository.CODE_COMMIT_20150413_LIST_ASSOCIATED_APPROVAL_RULE_TEMPLATES_FOR_REPOSITORY,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAssociatedApprovalRuleTemplatesForRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr](amazon_codecommit/models/enums/x_amz_target_list_associated_approval_rule_templates_for_repository.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[ListAssociatedApprovalRuleTemplatesForRepositoryErrorBody](amazon_codecommit/errors/list_associated_approval_rule_templates_for_repository_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_branches(x_amz_target: XAmzTargetListBranchesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more branches in a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_branches(XAmzTargetListBranches.CODE_COMMIT_20150413_LIST_BRANCHES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBranchesErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_branches(XAmzTargetListBranches.CODE_COMMIT_20150413_LIST_BRANCHES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBranchesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBranchesOrStr](amazon_codecommit/models/enums/x_amz_target_list_branches.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[ListBranchesErrorBody](amazon_codecommit/errors/list_branches_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_file_commit_history(x_amz_target: XAmzTargetListFileCommitHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of commits and changes to a specified file.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_file_commit_history(
        XAmzTargetListFileCommitHistory.CODE_COMMIT_20150413_LIST_FILE_COMMIT_HISTORY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFileCommitHistoryErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_file_commit_history(
        XAmzTargetListFileCommitHistory.CODE_COMMIT_20150413_LIST_FILE_COMMIT_HISTORY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListFileCommitHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListFileCommitHistoryOrStr](amazon_codecommit/models/enums/x_amz_target_list_file_commit_history.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[ListFileCommitHistoryErrorBody](amazon_codecommit/errors/list_file_commit_history_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about Amazon Web Servicestags for a specified Amazon Resource Name (ARN) in CodeCommit. For a list of valid resources in CodeCommit, see CodeCommit Resources and Operations in the CodeCommit User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_tags_for_resource(XAmzTargetListTagsForResource.CODE_COMMIT_20150413_LIST_TAGS_FOR_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_tags_for_resource(
        XAmzTargetListTagsForResource.CODE_COMMIT_20150413_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_codecommit/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_codecommit/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def merge_branches_by_fast_forward(x_amz_target: XAmzTargetMergeBranchesByFastForwardOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Merges two branches using the fast-forward merge strategy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.merge_branches_by_fast_forward(
        XAmzTargetMergeBranchesByFastForward.CODE_COMMIT_20150413_MERGE_BRANCHES_BY_FAST_FORWARD
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MergeBranchesByFastForwardErrorBody
```

**Async**

```python
try:
    await async_client.operations.merge_branches_by_fast_forward(
        XAmzTargetMergeBranchesByFastForward.CODE_COMMIT_20150413_MERGE_BRANCHES_BY_FAST_FORWARD
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MergeBranchesByFastForwardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetMergeBranchesByFastForwardOrStr](amazon_codecommit/models/enums/x_amz_target_merge_branches_by_fast_forward.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[MergeBranchesByFastForwardErrorBody](amazon_codecommit/errors/merge_branches_by_fast_forward_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def merge_branches_by_squash(x_amz_target: XAmzTargetMergeBranchesBySquashOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Merges two branches using the squash merge strategy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.merge_branches_by_squash(
        XAmzTargetMergeBranchesBySquash.CODE_COMMIT_20150413_MERGE_BRANCHES_BY_SQUASH
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MergeBranchesBySquashErrorBody
```

**Async**

```python
try:
    await async_client.operations.merge_branches_by_squash(
        XAmzTargetMergeBranchesBySquash.CODE_COMMIT_20150413_MERGE_BRANCHES_BY_SQUASH
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MergeBranchesBySquashErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetMergeBranchesBySquashOrStr](amazon_codecommit/models/enums/x_amz_target_merge_branches_by_squash.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[MergeBranchesBySquashErrorBody](amazon_codecommit/errors/merge_branches_by_squash_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def merge_branches_by_three_way(x_amz_target: XAmzTargetMergeBranchesByThreeWayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Merges two specified branches using the three-way merge strategy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.merge_branches_by_three_way(
        XAmzTargetMergeBranchesByThreeWay.CODE_COMMIT_20150413_MERGE_BRANCHES_BY_THREE_WAY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MergeBranchesByThreeWayErrorBody
```

**Async**

```python
try:
    await async_client.operations.merge_branches_by_three_way(
        XAmzTargetMergeBranchesByThreeWay.CODE_COMMIT_20150413_MERGE_BRANCHES_BY_THREE_WAY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MergeBranchesByThreeWayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetMergeBranchesByThreeWayOrStr](amazon_codecommit/models/enums/x_amz_target_merge_branches_by_three_way.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[MergeBranchesByThreeWayErrorBody](amazon_codecommit/errors/merge_branches_by_three_way_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def merge_pull_request_by_fast_forward(x_amz_target: XAmzTargetMergePullRequestByFastForwardOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attempts to merge the source commit of a pull request into the specified destination branch for that pull request at the specified commit using the fast-forward merge strategy. If the merge is successful, it closes the pull request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.merge_pull_request_by_fast_forward(
        XAmzTargetMergePullRequestByFastForward.CODE_COMMIT_20150413_MERGE_PULL_REQUEST_BY_FAST_FORWARD
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MergePullRequestByFastForwardErrorBody
```

**Async**

```python
try:
    await async_client.operations.merge_pull_request_by_fast_forward(
        XAmzTargetMergePullRequestByFastForward.CODE_COMMIT_20150413_MERGE_PULL_REQUEST_BY_FAST_FORWARD
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MergePullRequestByFastForwardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetMergePullRequestByFastForwardOrStr](amazon_codecommit/models/enums/x_amz_target_merge_pull_request_by_fast_forward.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[MergePullRequestByFastForwardErrorBody](amazon_codecommit/errors/merge_pull_request_by_fast_forward_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def merge_pull_request_by_squash(x_amz_target: XAmzTargetMergePullRequestBySquashOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attempts to merge the source commit of a pull request into the specified destination branch for that pull request at the specified commit using the squash merge strategy. If the merge is successful, it closes the pull request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.merge_pull_request_by_squash(
        XAmzTargetMergePullRequestBySquash.CODE_COMMIT_20150413_MERGE_PULL_REQUEST_BY_SQUASH
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MergePullRequestBySquashErrorBody
```

**Async**

```python
try:
    await async_client.operations.merge_pull_request_by_squash(
        XAmzTargetMergePullRequestBySquash.CODE_COMMIT_20150413_MERGE_PULL_REQUEST_BY_SQUASH
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MergePullRequestBySquashErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetMergePullRequestBySquashOrStr](amazon_codecommit/models/enums/x_amz_target_merge_pull_request_by_squash.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[MergePullRequestBySquashErrorBody](amazon_codecommit/errors/merge_pull_request_by_squash_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def merge_pull_request_by_three_way(x_amz_target: XAmzTargetMergePullRequestByThreeWayOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attempts to merge the source commit of a pull request into the specified destination branch for that pull request at the specified commit using the three-way merge strategy. If the merge is successful, it closes the pull request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.merge_pull_request_by_three_way(
        XAmzTargetMergePullRequestByThreeWay.CODE_COMMIT_20150413_MERGE_PULL_REQUEST_BY_THREE_WAY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MergePullRequestByThreeWayErrorBody
```

**Async**

```python
try:
    await async_client.operations.merge_pull_request_by_three_way(
        XAmzTargetMergePullRequestByThreeWay.CODE_COMMIT_20150413_MERGE_PULL_REQUEST_BY_THREE_WAY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type MergePullRequestByThreeWayErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetMergePullRequestByThreeWayOrStr](amazon_codecommit/models/enums/x_amz_target_merge_pull_request_by_three_way.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[MergePullRequestByThreeWayErrorBody](amazon_codecommit/errors/merge_pull_request_by_three_way_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def override_pull_request_approval_rules(x_amz_target: XAmzTargetOverridePullRequestApprovalRulesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets aside (overrides) all approval rule requirements for a specified pull request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.override_pull_request_approval_rules(
        XAmzTargetOverridePullRequestApprovalRules.CODE_COMMIT_20150413_OVERRIDE_PULL_REQUEST_APPROVAL_RULES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type OverridePullRequestApprovalRulesErrorBody
```

**Async**

```python
try:
    await async_client.operations.override_pull_request_approval_rules(
        XAmzTargetOverridePullRequestApprovalRules.CODE_COMMIT_20150413_OVERRIDE_PULL_REQUEST_APPROVAL_RULES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type OverridePullRequestApprovalRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOverridePullRequestApprovalRulesOrStr](amazon_codecommit/models/enums/x_amz_target_override_pull_request_approval_rules.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[OverridePullRequestApprovalRulesErrorBody](amazon_codecommit/errors/override_pull_request_approval_rules_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_comment_for_compared_commit(x_amz_target: XAmzTargetPostCommentForComparedCommitOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Posts a comment on the comparison between two commits.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.post_comment_for_compared_commit(
        XAmzTargetPostCommentForComparedCommit.CODE_COMMIT_20150413_POST_COMMENT_FOR_COMPARED_COMMIT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostCommentForComparedCommitErrorBody
```

**Async**

```python
try:
    await async_client.operations.post_comment_for_compared_commit(
        XAmzTargetPostCommentForComparedCommit.CODE_COMMIT_20150413_POST_COMMENT_FOR_COMPARED_COMMIT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostCommentForComparedCommitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPostCommentForComparedCommitOrStr](amazon_codecommit/models/enums/x_amz_target_post_comment_for_compared_commit.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[PostCommentForComparedCommitErrorBody](amazon_codecommit/errors/post_comment_for_compared_commit_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_comment_for_pull_request(x_amz_target: XAmzTargetPostCommentForPullRequestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Posts a comment on a pull request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.post_comment_for_pull_request(
        XAmzTargetPostCommentForPullRequest.CODE_COMMIT_20150413_POST_COMMENT_FOR_PULL_REQUEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostCommentForPullRequestErrorBody
```

**Async**

```python
try:
    await async_client.operations.post_comment_for_pull_request(
        XAmzTargetPostCommentForPullRequest.CODE_COMMIT_20150413_POST_COMMENT_FOR_PULL_REQUEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostCommentForPullRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPostCommentForPullRequestOrStr](amazon_codecommit/models/enums/x_amz_target_post_comment_for_pull_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[PostCommentForPullRequestErrorBody](amazon_codecommit/errors/post_comment_for_pull_request_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_comment_reply(x_amz_target: XAmzTargetPostCommentReplyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Posts a comment in reply to an existing comment on a comparison between commits or a pull request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.post_comment_reply(XAmzTargetPostCommentReply.CODE_COMMIT_20150413_POST_COMMENT_REPLY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostCommentReplyErrorBody
```

**Async**

```python
try:
    await async_client.operations.post_comment_reply(XAmzTargetPostCommentReply.CODE_COMMIT_20150413_POST_COMMENT_REPLY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PostCommentReplyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPostCommentReplyOrStr](amazon_codecommit/models/enums/x_amz_target_post_comment_reply.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[PostCommentReplyErrorBody](amazon_codecommit/errors/post_comment_reply_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_comment_reaction(x_amz_target: XAmzTargetPutCommentReactionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates a reaction to a specified comment for the user whose identity is used to make the request. You can only add or update a reaction for yourself. You cannot add, modify, or delete a reaction for another user.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.put_comment_reaction(XAmzTargetPutCommentReaction.CODE_COMMIT_20150413_PUT_COMMENT_REACTION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCommentReactionErrorBody
```

**Async**

```python
try:
    await async_client.operations.put_comment_reaction(
        XAmzTargetPutCommentReaction.CODE_COMMIT_20150413_PUT_COMMENT_REACTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutCommentReactionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutCommentReactionOrStr](amazon_codecommit/models/enums/x_amz_target_put_comment_reaction.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[PutCommentReactionErrorBody](amazon_codecommit/errors/put_comment_reaction_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates tags for a resource in CodeCommit. For a list of valid resources in CodeCommit, see CodeCommit Resources and Operations in the CodeCommit User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.tag_resource(XAmzTargetTagResource.CODE_COMMIT_20150413_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.tag_resource(XAmzTargetTagResource.CODE_COMMIT_20150413_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_codecommit/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_codecommit/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags for a resource in CodeCommit. For a list of valid resources in CodeCommit, see CodeCommit Resources and Operations in the CodeCommit User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.untag_resource(XAmzTargetUntagResource.CODE_COMMIT_20150413_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.operations.untag_resource(XAmzTargetUntagResource.CODE_COMMIT_20150413_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_codecommit/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_codecommit/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_approval_rule_template_content(x_amz_target: XAmzTargetUpdateApprovalRuleTemplateContentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the content of an approval rule template. You can change the number of required approvals, the membership of the approval rule, and whether an approval pool is defined.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.update_approval_rule_template_content(
        XAmzTargetUpdateApprovalRuleTemplateContent.CODE_COMMIT_20150413_UPDATE_APPROVAL_RULE_TEMPLATE_CONTENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApprovalRuleTemplateContentErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_approval_rule_template_content(
        XAmzTargetUpdateApprovalRuleTemplateContent.CODE_COMMIT_20150413_UPDATE_APPROVAL_RULE_TEMPLATE_CONTENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApprovalRuleTemplateContentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateApprovalRuleTemplateContentOrStr](amazon_codecommit/models/enums/x_amz_target_update_approval_rule_template_content.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdateApprovalRuleTemplateContentErrorBody](amazon_codecommit/errors/update_approval_rule_template_content_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_approval_rule_template_description(x_amz_target: XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the description for a specified approval rule template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.update_approval_rule_template_description(
        XAmzTargetUpdateApprovalRuleTemplateDescription.CODE_COMMIT_20150413_UPDATE_APPROVAL_RULE_TEMPLATE_DESCRIPTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApprovalRuleTemplateDescriptionErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_approval_rule_template_description(
        XAmzTargetUpdateApprovalRuleTemplateDescription.CODE_COMMIT_20150413_UPDATE_APPROVAL_RULE_TEMPLATE_DESCRIPTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApprovalRuleTemplateDescriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr](amazon_codecommit/models/enums/x_amz_target_update_approval_rule_template_description.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdateApprovalRuleTemplateDescriptionErrorBody](amazon_codecommit/errors/update_approval_rule_template_description_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_approval_rule_template_name(x_amz_target: XAmzTargetUpdateApprovalRuleTemplateNameOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the name of a specified approval rule template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.update_approval_rule_template_name(
        XAmzTargetUpdateApprovalRuleTemplateName.CODE_COMMIT_20150413_UPDATE_APPROVAL_RULE_TEMPLATE_NAME
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApprovalRuleTemplateNameErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_approval_rule_template_name(
        XAmzTargetUpdateApprovalRuleTemplateName.CODE_COMMIT_20150413_UPDATE_APPROVAL_RULE_TEMPLATE_NAME
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApprovalRuleTemplateNameErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateApprovalRuleTemplateNameOrStr](amazon_codecommit/models/enums/x_amz_target_update_approval_rule_template_name.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdateApprovalRuleTemplateNameErrorBody](amazon_codecommit/errors/update_approval_rule_template_name_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_default_branch(x_amz_target: XAmzTargetUpdateDefaultBranchOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets or changes the default branch name for the specified repository. If you use this operation to change the default branch name to the current default branch name, a success message is returned even though the default branch did not change.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.update_default_branch(XAmzTargetUpdateDefaultBranch.CODE_COMMIT_20150413_UPDATE_DEFAULT_BRANCH)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDefaultBranchErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_default_branch(
        XAmzTargetUpdateDefaultBranch.CODE_COMMIT_20150413_UPDATE_DEFAULT_BRANCH
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateDefaultBranchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateDefaultBranchOrStr](amazon_codecommit/models/enums/x_amz_target_update_default_branch.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdateDefaultBranchErrorBody](amazon_codecommit/errors/update_default_branch_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_pull_request_approval_rule_content(x_amz_target: XAmzTargetUpdatePullRequestApprovalRuleContentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the structure of an approval rule created specifically for a pull request. For example, you can change the number of required approvers and the approval pool for approvers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.update_pull_request_approval_rule_content(
        XAmzTargetUpdatePullRequestApprovalRuleContent.CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_APPROVAL_RULE_CONTENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePullRequestApprovalRuleContentErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_pull_request_approval_rule_content(
        XAmzTargetUpdatePullRequestApprovalRuleContent.CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_APPROVAL_RULE_CONTENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePullRequestApprovalRuleContentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePullRequestApprovalRuleContentOrStr](amazon_codecommit/models/enums/x_amz_target_update_pull_request_approval_rule_content.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdatePullRequestApprovalRuleContentErrorBody](amazon_codecommit/errors/update_pull_request_approval_rule_content_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_pull_request_approval_state(x_amz_target: XAmzTargetUpdatePullRequestApprovalStateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the state of a user's approval on a pull request. The user is derived from the signed-in account when the request is made.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.update_pull_request_approval_state(
        XAmzTargetUpdatePullRequestApprovalState.CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_APPROVAL_STATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePullRequestApprovalStateErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_pull_request_approval_state(
        XAmzTargetUpdatePullRequestApprovalState.CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_APPROVAL_STATE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePullRequestApprovalStateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePullRequestApprovalStateOrStr](amazon_codecommit/models/enums/x_amz_target_update_pull_request_approval_state.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdatePullRequestApprovalStateErrorBody](amazon_codecommit/errors/update_pull_request_approval_state_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_pull_request_description(x_amz_target: XAmzTargetUpdatePullRequestDescriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces the contents of the description of a pull request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.update_pull_request_description(
        XAmzTargetUpdatePullRequestDescription.CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_DESCRIPTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePullRequestDescriptionErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_pull_request_description(
        XAmzTargetUpdatePullRequestDescription.CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_DESCRIPTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePullRequestDescriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePullRequestDescriptionOrStr](amazon_codecommit/models/enums/x_amz_target_update_pull_request_description.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdatePullRequestDescriptionErrorBody](amazon_codecommit/errors/update_pull_request_description_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_pull_request_status(x_amz_target: XAmzTargetUpdatePullRequestStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status of a pull request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.update_pull_request_status(
        XAmzTargetUpdatePullRequestStatus.CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePullRequestStatusErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_pull_request_status(
        XAmzTargetUpdatePullRequestStatus.CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePullRequestStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePullRequestStatusOrStr](amazon_codecommit/models/enums/x_amz_target_update_pull_request_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdatePullRequestStatusErrorBody](amazon_codecommit/errors/update_pull_request_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_pull_request_title(x_amz_target: XAmzTargetUpdatePullRequestTitleOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces the title of a pull request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.update_pull_request_title(
        XAmzTargetUpdatePullRequestTitle.CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_TITLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePullRequestTitleErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_pull_request_title(
        XAmzTargetUpdatePullRequestTitle.CODE_COMMIT_20150413_UPDATE_PULL_REQUEST_TITLE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePullRequestTitleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePullRequestTitleOrStr](amazon_codecommit/models/enums/x_amz_target_update_pull_request_title.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdatePullRequestTitleErrorBody](amazon_codecommit/errors/update_pull_request_title_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_repository_description(x_amz_target: XAmzTargetUpdateRepositoryDescriptionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Sets or changes the comment or description for a repository. The description field for a repository accepts all HTML characters and all valid Unicode characters. Applications that do not HTML-encode the description and display it in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description field in any application that uses this API to display the repository description on a webpage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.update_repository_description(
        XAmzTargetUpdateRepositoryDescription.CODE_COMMIT_20150413_UPDATE_REPOSITORY_DESCRIPTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRepositoryDescriptionErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_repository_description(
        XAmzTargetUpdateRepositoryDescription.CODE_COMMIT_20150413_UPDATE_REPOSITORY_DESCRIPTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRepositoryDescriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRepositoryDescriptionOrStr](amazon_codecommit/models/enums/x_amz_target_update_repository_description.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdateRepositoryDescriptionErrorBody](amazon_codecommit/errors/update_repository_description_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_repository_encryption_key(x_amz_target: XAmzTargetUpdateRepositoryEncryptionKeyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the Key Management Service encryption key used to encrypt and decrypt a CodeCommit repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.update_repository_encryption_key(
        XAmzTargetUpdateRepositoryEncryptionKey.CODE_COMMIT_20150413_UPDATE_REPOSITORY_ENCRYPTION_KEY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRepositoryEncryptionKeyErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_repository_encryption_key(
        XAmzTargetUpdateRepositoryEncryptionKey.CODE_COMMIT_20150413_UPDATE_REPOSITORY_ENCRYPTION_KEY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRepositoryEncryptionKeyErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRepositoryEncryptionKeyOrStr](amazon_codecommit/models/enums/x_amz_target_update_repository_encryption_key.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdateRepositoryEncryptionKeyErrorBody](amazon_codecommit/errors/update_repository_encryption_key_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_repository_name(x_amz_target: XAmzTargetUpdateRepositoryNameOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Renames a repository. The repository name must be unique across the calling Amazon Web Services account. Repository names are limited to 100 alphanumeric, dash, and underscore characters, and cannot include certain characters. The suffix .git is prohibited. For more information about the limits on repository names, see Quotas in the CodeCommit User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.update_repository_name(XAmzTargetUpdateRepositoryName.CODE_COMMIT_20150413_UPDATE_REPOSITORY_NAME)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRepositoryNameErrorBody
```

**Async**

```python
try:
    await async_client.operations.update_repository_name(
        XAmzTargetUpdateRepositoryName.CODE_COMMIT_20150413_UPDATE_REPOSITORY_NAME
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateRepositoryNameErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateRepositoryNameOrStr](amazon_codecommit/models/enums/x_amz_target_update_repository_name.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[UpdateRepositoryNameErrorBody](amazon_codecommit/errors/update_repository_name_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## PullRequestApi

> Source: [PullRequestApi](amazon_codecommit/apis/pull_request_api.py)

<details>
<summary><code>def create_pull_request(x_amz_target: XAmzTargetAwsCodeCommitPullRequestApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a pull request in the specified repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.pull_request_api.create_pull_request(
        XAmzTargetAwsCodeCommitPullRequestApi.CODE_COMMIT_20150413_CREATE_PULL_REQUEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePullRequestErrorBody
```

**Async**

```python
try:
    await async_client.pull_request_api.create_pull_request(
        XAmzTargetAwsCodeCommitPullRequestApi.CODE_COMMIT_20150413_CREATE_PULL_REQUEST
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePullRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCodeCommitPullRequestApiOrStr](amazon_codecommit/models/enums/x_amz_target_aws_code_commit_pull_request_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[CreatePullRequestErrorBody](amazon_codecommit/errors/create_pull_request_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_pull_request(x_amz_target: XAmzTargetGetPullRequestOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about a pull request in a specified repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.pull_request_api.get_pull_request(XAmzTargetGetPullRequest.CODE_COMMIT_20150413_GET_PULL_REQUEST)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPullRequestErrorBody
```

**Async**

```python
try:
    await async_client.pull_request_api.get_pull_request(XAmzTargetGetPullRequest.CODE_COMMIT_20150413_GET_PULL_REQUEST)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPullRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPullRequestOrStr](amazon_codecommit/models/enums/x_amz_target_get_pull_request.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetPullRequestErrorBody](amazon_codecommit/errors/get_pull_request_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_pull_requests(x_amz_target: XAmzTargetListPullRequestsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of pull requests for a specified repository. The return list can be refined by pull request status or pull request author ARN.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.pull_request_api.list_pull_requests(XAmzTargetListPullRequests.CODE_COMMIT_20150413_LIST_PULL_REQUESTS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPullRequestsErrorBody
```

**Async**

```python
try:
    await async_client.pull_request_api.list_pull_requests(
        XAmzTargetListPullRequests.CODE_COMMIT_20150413_LIST_PULL_REQUESTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPullRequestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPullRequestsOrStr](amazon_codecommit/models/enums/x_amz_target_list_pull_requests.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[ListPullRequestsErrorBody](amazon_codecommit/errors/list_pull_requests_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Repository

> Source: [Repository](amazon_codecommit/apis/repository.py)

<details>
<summary><code>def batch_get_repositories(x_amz_target: XAmzTargetAwsCodeCommitRepositoryApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about one or more repositories. The description field for a repository accepts all HTML characters and all valid Unicode characters. Applications that do not HTML-encode the description and display it in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description field in any application that uses this API to display the repository description on a webpage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.repository.batch_get_repositories(
        XAmzTargetAwsCodeCommitRepositoryApi.CODE_COMMIT_20150413_BATCH_GET_REPOSITORIES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetRepositoriesErrorBody
```

**Async**

```python
try:
    await async_client.repository.batch_get_repositories(
        XAmzTargetAwsCodeCommitRepositoryApi.CODE_COMMIT_20150413_BATCH_GET_REPOSITORIES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type BatchGetRepositoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCodeCommitRepositoryApiOrStr](amazon_codecommit/models/enums/x_amz_target_aws_code_commit_repository_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[BatchGetRepositoriesErrorBody](amazon_codecommit/errors/batch_get_repositories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_repository(x_amz_target: XAmzTargetCreateRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new, empty repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.repository.create_repository(XAmzTargetCreateRepository.CODE_COMMIT_20150413_CREATE_REPOSITORY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRepositoryErrorBody
```

**Async**

```python
try:
    await async_client.repository.create_repository(XAmzTargetCreateRepository.CODE_COMMIT_20150413_CREATE_REPOSITORY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateRepositoryOrStr](amazon_codecommit/models/enums/x_amz_target_create_repository.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[CreateRepositoryErrorBody](amazon_codecommit/errors/create_repository_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_repository(x_amz_target: XAmzTargetDeleteRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a repository. If a specified repository was already deleted, a null repository ID is returned. Deleting a repository also deletes all associated objects and metadata. After a repository is deleted, all future push calls to the deleted repository fail.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.repository.delete_repository(XAmzTargetDeleteRepository.CODE_COMMIT_20150413_DELETE_REPOSITORY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRepositoryErrorBody
```

**Async**

```python
try:
    await async_client.repository.delete_repository(XAmzTargetDeleteRepository.CODE_COMMIT_20150413_DELETE_REPOSITORY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteRepositoryOrStr](amazon_codecommit/models/enums/x_amz_target_delete_repository.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[DeleteRepositoryErrorBody](amazon_codecommit/errors/delete_repository_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_repository(x_amz_target: XAmzTargetGetRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns information about a repository. The description field for a repository accepts all HTML characters and all valid Unicode characters. Applications that do not HTML-encode the description and display it in a webpage can expose users to potentially malicious code. Make sure that you HTML-encode the description field in any application that uses this API to display the repository description on a webpage.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.repository.get_repository(XAmzTargetGetRepository.CODE_COMMIT_20150413_GET_REPOSITORY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryErrorBody
```

**Async**

```python
try:
    await async_client.repository.get_repository(XAmzTargetGetRepository.CODE_COMMIT_20150413_GET_REPOSITORY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetRepositoryOrStr](amazon_codecommit/models/enums/x_amz_target_get_repository.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetRepositoryErrorBody](amazon_codecommit/errors/get_repository_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_repositories(x_amz_target: XAmzTargetListRepositoriesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about one or more repositories.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.repository.list_repositories(XAmzTargetListRepositories.CODE_COMMIT_20150413_LIST_REPOSITORIES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRepositoriesErrorBody
```

**Async**

```python
try:
    await async_client.repository.list_repositories(XAmzTargetListRepositories.CODE_COMMIT_20150413_LIST_REPOSITORIES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRepositoriesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRepositoriesOrStr](amazon_codecommit/models/enums/x_amz_target_list_repositories.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[ListRepositoriesErrorBody](amazon_codecommit/errors/list_repositories_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_repositories_for_approval_rule_template(x_amz_target: XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all repositories associated with the specified approval rule template.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.repository.list_repositories_for_approval_rule_template(
        XAmzTargetListRepositoriesForApprovalRuleTemplate.CODE_COMMIT_20150413_LIST_REPOSITORIES_FOR_APPROVAL_RULE_TEMPLATE,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRepositoriesForApprovalRuleTemplateErrorBody
```

**Async**

```python
try:
    await async_client.repository.list_repositories_for_approval_rule_template(
        XAmzTargetListRepositoriesForApprovalRuleTemplate.CODE_COMMIT_20150413_LIST_REPOSITORIES_FOR_APPROVAL_RULE_TEMPLATE,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRepositoriesForApprovalRuleTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr](amazon_codecommit/models/enums/x_amz_target_list_repositories_for_approval_rule_template.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[ListRepositoriesForApprovalRuleTemplateErrorBody](amazon_codecommit/errors/list_repositories_for_approval_rule_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## RepositoryTriggerApi

> Source: [RepositoryTriggerApi](amazon_codecommit/apis/repository_trigger_api.py)

<details>
<summary><code>def get_repository_triggers(x_amz_target: XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets information about triggers configured for a repository.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.repository_trigger_api.get_repository_triggers(
        XAmzTargetAwsCodeCommitRepositoryTriggerApi.CODE_COMMIT_20150413_GET_REPOSITORY_TRIGGERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryTriggersErrorBody
```

**Async**

```python
try:
    await async_client.repository_trigger_api.get_repository_triggers(
        XAmzTargetAwsCodeCommitRepositoryTriggerApi.CODE_COMMIT_20150413_GET_REPOSITORY_TRIGGERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRepositoryTriggersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr](amazon_codecommit/models/enums/x_amz_target_aws_code_commit_repository_trigger_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[GetRepositoryTriggersErrorBody](amazon_codecommit/errors/get_repository_triggers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_repository_triggers(x_amz_target: XAmzTargetPutRepositoryTriggersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Replaces all triggers for a repository. Used to create or delete triggers.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.repository_trigger_api.put_repository_triggers(
        XAmzTargetPutRepositoryTriggers.CODE_COMMIT_20150413_PUT_REPOSITORY_TRIGGERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutRepositoryTriggersErrorBody
```

**Async**

```python
try:
    await async_client.repository_trigger_api.put_repository_triggers(
        XAmzTargetPutRepositoryTriggers.CODE_COMMIT_20150413_PUT_REPOSITORY_TRIGGERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutRepositoryTriggersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutRepositoryTriggersOrStr](amazon_codecommit/models/enums/x_amz_target_put_repository_triggers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[PutRepositoryTriggersErrorBody](amazon_codecommit/errors/put_repository_triggers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def test_repository_triggers(x_amz_target: XAmzTargetTestRepositoryTriggersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tests the functionality of repository triggers by sending information to the trigger target. If real data is available in the repository, the test sends data from the last commit. If no data is available, sample data is generated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.repository_trigger_api.test_repository_triggers(
        XAmzTargetTestRepositoryTriggers.CODE_COMMIT_20150413_TEST_REPOSITORY_TRIGGERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestRepositoryTriggersErrorBody
```

**Async**

```python
try:
    await async_client.repository_trigger_api.test_repository_triggers(
        XAmzTargetTestRepositoryTriggers.CODE_COMMIT_20150413_TEST_REPOSITORY_TRIGGERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TestRepositoryTriggersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTestRepositoryTriggersOrStr](amazon_codecommit/models/enums/x_amz_target_test_repository_triggers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_codecommit/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_codecommit/core/exceptions.py)&#91;[TestRepositoryTriggersErrorBody](amazon_codecommit/errors/test_repository_triggers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_codecommit/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_codecommit/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

