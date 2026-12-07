<!-- Generated file — do not edit; regenerated with the SDK. -->

# CommitApi — operations

Accessor: `client.commit_api` · Source: `amazon_codecommit/apis/commit_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.commit_api.batch_get_commits

- **Route**: `POST /#BatchGetCommits`
- **Auth**: `sigv4`
- **Signature**: `def batch_get_commits(x_amz_target: XAmzTargetAwsCodeCommitCommitApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, BatchGetCommitsErrorBody]`
- **Error**: `BatchGetCommitsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCodeCommitCommitApiOrStr` | `amazon_codecommit/models/enums/x_amz_target_aws_code_commit_commit_api.py` |
| `BatchGetCommitsErrorBody` | `amazon_codecommit/errors/batch_get_commits_error.py` |

### client.commit_api.create_commit

- **Route**: `POST /#CreateCommit`
- **Auth**: `sigv4`
- **Signature**: `def create_commit(x_amz_target: XAmzTargetCreateCommitOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateCommitErrorBody]`
- **Error**: `CreateCommitErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateCommitOrStr` | `amazon_codecommit/models/enums/x_amz_target_create_commit.py` |
| `CreateCommitErrorBody` | `amazon_codecommit/errors/create_commit_error.py` |

### client.commit_api.get_commit

- **Route**: `POST /#GetCommit`
- **Auth**: `sigv4`
- **Signature**: `def get_commit(x_amz_target: XAmzTargetGetCommitOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCommitErrorBody]`
- **Error**: `GetCommitErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCommitOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_commit.py` |
| `GetCommitErrorBody` | `amazon_codecommit/errors/get_commit_error.py` |

