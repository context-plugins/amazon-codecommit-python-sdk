<!-- Generated file — do not edit; regenerated with the SDK. -->

# PullRequestApi — operations

Accessor: `client.pull_request_api` · Source: `amazon_codecommit/apis/pull_request_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.pull_request_api.create_pull_request

- **Route**: `POST /#CreatePullRequest`
- **Auth**: `sigv4`
- **Signature**: `def create_pull_request(x_amz_target: XAmzTargetAwsCodeCommitPullRequestApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePullRequestErrorBody]`
- **Error**: `CreatePullRequestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCodeCommitPullRequestApiOrStr` | `amazon_codecommit/models/enums/x_amz_target_aws_code_commit_pull_request_api.py` |
| `CreatePullRequestErrorBody` | `amazon_codecommit/errors/create_pull_request_error.py` |

### client.pull_request_api.get_pull_request

- **Route**: `POST /#GetPullRequest`
- **Auth**: `sigv4`
- **Signature**: `def get_pull_request(x_amz_target: XAmzTargetGetPullRequestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPullRequestErrorBody]`
- **Error**: `GetPullRequestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPullRequestOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_pull_request.py` |
| `GetPullRequestErrorBody` | `amazon_codecommit/errors/get_pull_request_error.py` |

### client.pull_request_api.list_pull_requests

- **Route**: `POST /#ListPullRequests`
- **Auth**: `sigv4`
- **Signature**: `def list_pull_requests(x_amz_target: XAmzTargetListPullRequestsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPullRequestsErrorBody]`
- **Error**: `ListPullRequestsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPullRequestsOrStr` | `amazon_codecommit/models/enums/x_amz_target_list_pull_requests.py` |
| `ListPullRequestsErrorBody` | `amazon_codecommit/errors/list_pull_requests_error.py` |

