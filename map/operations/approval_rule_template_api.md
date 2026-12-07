<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApprovalRuleTemplateApi — operations

Accessor: `client.approval_rule_template_api` · Source: `amazon_codecommit/apis/approval_rule_template_api.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.approval_rule_template_api.associate_approval_rule_template_with_repository

- **Route**: `POST /#AssociateApprovalRuleTemplateWithRepository`
- **Auth**: `sigv4`
- **Signature**: `def associate_approval_rule_template_with_repository(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateApprovalRuleTemplateWithRepositoryErrorBody]`
- **Error**: `AssociateApprovalRuleTemplateWithRepositoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_codecommit/models/enums/x_amz_target.py` |
| `AssociateApprovalRuleTemplateWithRepositoryErrorBody` | `amazon_codecommit/errors/associate_approval_rule_template_with_repository_error.py` |

### client.approval_rule_template_api.batch_associate_approval_rule_template_with_repositories

- **Route**: `POST /#BatchAssociateApprovalRuleTemplateWithRepositories`
- **Auth**: `sigv4`
- **Signature**: `def batch_associate_approval_rule_template_with_repositories(x_amz_target: XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchAssociateApprovalRuleTemplateWithRepositoriesErrorBody]`
- **Error**: `BatchAssociateApprovalRuleTemplateWithRepositoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchAssociateApprovalRuleTemplateWithRepositoriesOrStr` | `amazon_codecommit/models/enums/x_amz_target_batch_associate_approval_rule_template_with_repositories.py` |
| `BatchAssociateApprovalRuleTemplateWithRepositoriesErrorBody` | `amazon_codecommit/errors/batch_associate_approval_rule_template_with_repositories_error.py` |

### client.approval_rule_template_api.batch_disassociate_approval_rule_template_from_repositories

- **Route**: `POST /#BatchDisassociateApprovalRuleTemplateFromRepositories`
- **Auth**: `sigv4`
- **Signature**: `def batch_disassociate_approval_rule_template_from_repositories(x_amz_target: XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorBody]`
- **Error**: `BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetBatchDisassociateApprovalRuleTemplateFromRepositoriesOrStr` | `amazon_codecommit/models/enums/x_amz_target_batch_disassociate_approval_rule_template_from_repositories.py` |
| `BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorBody` | `amazon_codecommit/errors/batch_disassociate_approval_rule_template_from_repositories_error.py` |

### client.approval_rule_template_api.create_approval_rule_template

- **Route**: `POST /#CreateApprovalRuleTemplate`
- **Auth**: `sigv4`
- **Signature**: `def create_approval_rule_template(x_amz_target: XAmzTargetCreateApprovalRuleTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateApprovalRuleTemplateErrorBody]`
- **Error**: `CreateApprovalRuleTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateApprovalRuleTemplateOrStr` | `amazon_codecommit/models/enums/x_amz_target_create_approval_rule_template.py` |
| `CreateApprovalRuleTemplateErrorBody` | `amazon_codecommit/errors/create_approval_rule_template_error.py` |

### client.approval_rule_template_api.delete_approval_rule_template

- **Route**: `POST /#DeleteApprovalRuleTemplate`
- **Auth**: `sigv4`
- **Signature**: `def delete_approval_rule_template(x_amz_target: XAmzTargetDeleteApprovalRuleTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApprovalRuleTemplateErrorBody]`
- **Error**: `DeleteApprovalRuleTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteApprovalRuleTemplateOrStr` | `amazon_codecommit/models/enums/x_amz_target_delete_approval_rule_template.py` |
| `DeleteApprovalRuleTemplateErrorBody` | `amazon_codecommit/errors/delete_approval_rule_template_error.py` |

### client.approval_rule_template_api.disassociate_approval_rule_template_from_repository

- **Route**: `POST /#DisassociateApprovalRuleTemplateFromRepository`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_approval_rule_template_from_repository(x_amz_target: XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DisassociateApprovalRuleTemplateFromRepositoryErrorBody]`
- **Error**: `DisassociateApprovalRuleTemplateFromRepositoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDisassociateApprovalRuleTemplateFromRepositoryOrStr` | `amazon_codecommit/models/enums/x_amz_target_disassociate_approval_rule_template_from_repository.py` |
| `DisassociateApprovalRuleTemplateFromRepositoryErrorBody` | `amazon_codecommit/errors/disassociate_approval_rule_template_from_repository_error.py` |

### client.approval_rule_template_api.get_approval_rule_template

- **Route**: `POST /#GetApprovalRuleTemplate`
- **Auth**: `sigv4`
- **Signature**: `def get_approval_rule_template(x_amz_target: XAmzTargetGetApprovalRuleTemplateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetApprovalRuleTemplateErrorBody]`
- **Error**: `GetApprovalRuleTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetApprovalRuleTemplateOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_approval_rule_template.py` |
| `GetApprovalRuleTemplateErrorBody` | `amazon_codecommit/errors/get_approval_rule_template_error.py` |

### client.approval_rule_template_api.list_approval_rule_templates

- **Route**: `POST /#ListApprovalRuleTemplates`
- **Auth**: `sigv4`
- **Signature**: `def list_approval_rule_templates(x_amz_target: XAmzTargetListApprovalRuleTemplatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApprovalRuleTemplatesErrorBody]`
- **Error**: `ListApprovalRuleTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApprovalRuleTemplatesOrStr` | `amazon_codecommit/models/enums/x_amz_target_list_approval_rule_templates.py` |
| `ListApprovalRuleTemplatesErrorBody` | `amazon_codecommit/errors/list_approval_rule_templates_error.py` |

