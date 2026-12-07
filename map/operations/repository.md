<!-- Generated file — do not edit; regenerated with the SDK. -->

# Repository — operations

Accessor: `client.repository` · Source: `amazon_codecommit/apis/repository.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.repository.batch_get_repositories

- **Route**: `POST /#BatchGetRepositories`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_repositories(x_amz_target: XAmzTargetAwsCodeCommitRepositoryApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetRepositoriesErrorBody]`
- **Error**: `BatchGetRepositoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCodeCommitRepositoryApiOrStr` | `amazon_codecommit/models/enums/x_amz_target_aws_code_commit_repository_api.py` |
| `BatchGetRepositoriesErrorBody` | `amazon_codecommit/errors/batch_get_repositories_error.py` |

### client.repository.create_repository

- **Route**: `POST /#CreateRepository`
- **Auth**: `sigv4`
- **Signature**: `def create_repository(x_amz_target: XAmzTargetCreateRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRepositoryErrorBody]`
- **Error**: `CreateRepositoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateRepositoryOrStr` | `amazon_codecommit/models/enums/x_amz_target_create_repository.py` |
| `CreateRepositoryErrorBody` | `amazon_codecommit/errors/create_repository_error.py` |

### client.repository.delete_repository

- **Route**: `POST /#DeleteRepository`
- **Auth**: `sigv4`
- **Signature**: `def delete_repository(x_amz_target: XAmzTargetDeleteRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRepositoryErrorBody]`
- **Error**: `DeleteRepositoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteRepositoryOrStr` | `amazon_codecommit/models/enums/x_amz_target_delete_repository.py` |
| `DeleteRepositoryErrorBody` | `amazon_codecommit/errors/delete_repository_error.py` |

### client.repository.get_repository

- **Route**: `POST /#GetRepository`
- **Auth**: `sigv4`
- **Signature**: `def get_repository(x_amz_target: XAmzTargetGetRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRepositoryErrorBody]`
- **Error**: `GetRepositoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetRepositoryOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_repository.py` |
| `GetRepositoryErrorBody` | `amazon_codecommit/errors/get_repository_error.py` |

### client.repository.list_repositories

- **Route**: `POST /#ListRepositories`
- **Auth**: `sigv4`
- **Signature**: `def list_repositories(x_amz_target: XAmzTargetListRepositoriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRepositoriesErrorBody]`
- **Error**: `ListRepositoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRepositoriesOrStr` | `amazon_codecommit/models/enums/x_amz_target_list_repositories.py` |
| `ListRepositoriesErrorBody` | `amazon_codecommit/errors/list_repositories_error.py` |

### client.repository.list_repositories_for_approval_rule_template

- **Route**: `POST /#ListRepositoriesForApprovalRuleTemplate`
- **Auth**: `sigv4`
- **Signature**: `def list_repositories_for_approval_rule_template(x_amz_target: XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRepositoriesForApprovalRuleTemplateErrorBody]`
- **Error**: `ListRepositoriesForApprovalRuleTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRepositoriesForApprovalRuleTemplateOrStr` | `amazon_codecommit/models/enums/x_amz_target_list_repositories_for_approval_rule_template.py` |
| `ListRepositoriesForApprovalRuleTemplateErrorBody` | `amazon_codecommit/errors/list_repositories_for_approval_rule_template_error.py` |

