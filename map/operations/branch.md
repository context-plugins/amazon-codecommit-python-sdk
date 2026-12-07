<!-- Generated file — do not edit; regenerated with the SDK. -->

# Branch — operations

Accessor: `client.branch` · Source: `amazon_codecommit/apis/branch.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.branch.create_branch

- **Route**: `POST /#CreateBranch`
- **Auth**: `sigv4`
- **Signature**: `def create_branch(x_amz_target: XAmzTargetAwsCodeCommitBranchApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateBranchErrorBody]`
- **Error**: `CreateBranchErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCodeCommitBranchApiOrStr` | `amazon_codecommit/models/enums/x_amz_target_aws_code_commit_branch_api.py` |
| `CreateBranchErrorBody` | `amazon_codecommit/errors/create_branch_error.py` |

### client.branch.delete_branch

- **Route**: `POST /#DeleteBranch`
- **Auth**: `sigv4`
- **Signature**: `def delete_branch(x_amz_target: XAmzTargetDeleteBranchOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteBranchErrorBody]`
- **Error**: `DeleteBranchErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteBranchOrStr` | `amazon_codecommit/models/enums/x_amz_target_delete_branch.py` |
| `DeleteBranchErrorBody` | `amazon_codecommit/errors/delete_branch_error.py` |

### client.branch.get_branch

- **Route**: `POST /#GetBranch`
- **Auth**: `sigv4`
- **Signature**: `def get_branch(x_amz_target: XAmzTargetGetBranchOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBranchErrorBody]`
- **Error**: `GetBranchErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBranchOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_branch.py` |
| `GetBranchErrorBody` | `amazon_codecommit/errors/get_branch_error.py` |

