<!-- Generated file — do not edit; regenerated with the SDK. -->

# RepositoryTriggerApi — operations

Accessor: `client.repository_trigger_api` · Source: `amazon_codecommit/apis/repository_trigger_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.repository_trigger_api.get_repository_triggers

- **Route**: `POST /#GetRepositoryTriggers`
- **Auth**: `sigv4`
- **Signature**: `def get_repository_triggers(x_amz_target: XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRepositoryTriggersErrorBody]`
- **Error**: `GetRepositoryTriggersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCodeCommitRepositoryTriggerApiOrStr` | `amazon_codecommit/models/enums/x_amz_target_aws_code_commit_repository_trigger_api.py` |
| `GetRepositoryTriggersErrorBody` | `amazon_codecommit/errors/get_repository_triggers_error.py` |

### client.repository_trigger_api.put_repository_triggers

- **Route**: `POST /#PutRepositoryTriggers`
- **Auth**: `sigv4`
- **Signature**: `def put_repository_triggers(x_amz_target: XAmzTargetPutRepositoryTriggersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRepositoryTriggersErrorBody]`
- **Error**: `PutRepositoryTriggersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutRepositoryTriggersOrStr` | `amazon_codecommit/models/enums/x_amz_target_put_repository_triggers.py` |
| `PutRepositoryTriggersErrorBody` | `amazon_codecommit/errors/put_repository_triggers_error.py` |

### client.repository_trigger_api.test_repository_triggers

- **Route**: `POST /#TestRepositoryTriggers`
- **Auth**: `sigv4`
- **Signature**: `def test_repository_triggers(x_amz_target: XAmzTargetTestRepositoryTriggersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TestRepositoryTriggersErrorBody]`
- **Error**: `TestRepositoryTriggersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTestRepositoryTriggersOrStr` | `amazon_codecommit/models/enums/x_amz_target_test_repository_triggers.py` |
| `TestRepositoryTriggersErrorBody` | `amazon_codecommit/errors/test_repository_triggers_error.py` |

