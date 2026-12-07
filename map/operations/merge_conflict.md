<!-- Generated file — do not edit; regenerated with the SDK. -->

# MergeConflict — operations

Accessor: `client.merge_conflict` · Source: `amazon_codecommit/apis/merge_conflict.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.merge_conflict.batch_describe_merge_conflicts

- **Route**: `POST /#BatchDescribeMergeConflicts`
- **Auth**: `sigv4`
- **Signature**: `def batch_describe_merge_conflicts(x_amz_target: XAmzTargetAwsCodeCommitMergeConflictApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchDescribeMergeConflictsErrorBody]`
- **Error**: `BatchDescribeMergeConflictsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCodeCommitMergeConflictApiOrStr` | `amazon_codecommit/models/enums/x_amz_target_aws_code_commit_merge_conflict_api.py` |
| `BatchDescribeMergeConflictsErrorBody` | `amazon_codecommit/errors/batch_describe_merge_conflicts_error.py` |

### client.merge_conflict.describe_merge_conflicts

- **Route**: `POST /#DescribeMergeConflicts`
- **Auth**: `sigv4`
- **Signature**: `def describe_merge_conflicts(x_amz_target: XAmzTargetDescribeMergeConflictsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeMergeConflictsErrorBody]`
- **Error**: `DescribeMergeConflictsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeMergeConflictsOrStr` | `amazon_codecommit/models/enums/x_amz_target_describe_merge_conflicts.py` |
| `DescribeMergeConflictsErrorBody` | `amazon_codecommit/errors/describe_merge_conflicts_error.py` |

### client.merge_conflict.get_merge_conflicts

- **Route**: `POST /#GetMergeConflicts`
- **Auth**: `sigv4`
- **Signature**: `def get_merge_conflicts(x_amz_target: XAmzTargetGetMergeConflictsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetMergeConflictsErrorBody]`
- **Error**: `GetMergeConflictsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetMergeConflictsOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_merge_conflicts.py` |
| `GetMergeConflictsErrorBody` | `amazon_codecommit/errors/get_merge_conflicts_error.py` |

