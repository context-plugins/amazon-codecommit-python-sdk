<!-- Generated file — do not edit; regenerated with the SDK. -->

# CommentApi — operations

Accessor: `client.comment_api` · Source: `amazon_codecommit/apis/comment_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.comment_api.get_comment

- **Route**: `POST /#GetComment`
- **Auth**: `sigv4`
- **Signature**: `def get_comment(x_amz_target: XAmzTargetAwsCodeCommitCommentApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCommentErrorBody]`
- **Error**: `GetCommentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCodeCommitCommentApiOrStr` | `amazon_codecommit/models/enums/x_amz_target_aws_code_commit_comment_api.py` |
| `GetCommentErrorBody` | `amazon_codecommit/errors/get_comment_error.py` |

### client.comment_api.get_comments_for_compared_commit

- **Route**: `POST /#GetCommentsForComparedCommit`
- **Auth**: `sigv4`
- **Signature**: `def get_comments_for_compared_commit(x_amz_target: XAmzTargetGetCommentsForComparedCommitOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCommentsForComparedCommitErrorBody]`
- **Error**: `GetCommentsForComparedCommitErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCommentsForComparedCommitOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_comments_for_compared_commit.py` |
| `GetCommentsForComparedCommitErrorBody` | `amazon_codecommit/errors/get_comments_for_compared_commit_error.py` |

### client.comment_api.get_comments_for_pull_request

- **Route**: `POST /#GetCommentsForPullRequest`
- **Auth**: `sigv4`
- **Signature**: `def get_comments_for_pull_request(x_amz_target: XAmzTargetGetCommentsForPullRequestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCommentsForPullRequestErrorBody]`
- **Error**: `GetCommentsForPullRequestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCommentsForPullRequestOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_comments_for_pull_request.py` |
| `GetCommentsForPullRequestErrorBody` | `amazon_codecommit/errors/get_comments_for_pull_request_error.py` |

### client.comment_api.update_comment

- **Route**: `POST /#UpdateComment`
- **Auth**: `sigv4`
- **Signature**: `def update_comment(x_amz_target: XAmzTargetUpdateCommentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateCommentErrorBody]`
- **Error**: `UpdateCommentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateCommentOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_comment.py` |
| `UpdateCommentErrorBody` | `amazon_codecommit/errors/update_comment_error.py` |

