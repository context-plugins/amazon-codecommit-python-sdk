<!-- Generated file — do not edit; regenerated with the SDK. -->

# FileApi — operations

Accessor: `client.file_api` · Source: `amazon_codecommit/apis/file_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.file_api.delete_file

- **Route**: `POST /#DeleteFile`
- **Auth**: `sigv4`
- **Signature**: `def delete_file(x_amz_target: XAmzTargetAwsCodeCommitFileApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteFileErrorBody]`
- **Error**: `DeleteFileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCodeCommitFileApiOrStr` | `amazon_codecommit/models/enums/x_amz_target_aws_code_commit_file_api.py` |
| `DeleteFileErrorBody` | `amazon_codecommit/errors/delete_file_error.py` |

### client.file_api.get_file

- **Route**: `POST /#GetFile`
- **Auth**: `sigv4`
- **Signature**: `def get_file(x_amz_target: XAmzTargetGetFileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetFileErrorBody]`
- **Error**: `GetFileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetFileOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_file.py` |
| `GetFileErrorBody` | `amazon_codecommit/errors/get_file_error.py` |

### client.file_api.put_file

- **Route**: `POST /#PutFile`
- **Auth**: `sigv4`
- **Signature**: `def put_file(x_amz_target: XAmzTargetPutFileOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutFileErrorBody]`
- **Error**: `PutFileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutFileOrStr` | `amazon_codecommit/models/enums/x_amz_target_put_file.py` |
| `PutFileErrorBody` | `amazon_codecommit/errors/put_file_error.py` |

