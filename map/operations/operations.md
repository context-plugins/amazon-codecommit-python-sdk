<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_codecommit/apis/operations.py` · 44 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.create_pull_request_approval_rule

- **Route**: `POST /#CreatePullRequestApprovalRule`
- **Auth**: `sigv4`
- **Signature**: `def create_pull_request_approval_rule(x_amz_target: XAmzTargetCreatePullRequestApprovalRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePullRequestApprovalRuleErrorBody]`
- **Error**: `CreatePullRequestApprovalRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePullRequestApprovalRuleOrStr` | `amazon_codecommit/models/enums/x_amz_target_create_pull_request_approval_rule.py` |
| `CreatePullRequestApprovalRuleErrorBody` | `amazon_codecommit/errors/create_pull_request_approval_rule_error.py` |

### client.operations.create_unreferenced_merge_commit

- **Route**: `POST /#CreateUnreferencedMergeCommit`
- **Auth**: `sigv4`
- **Signature**: `def create_unreferenced_merge_commit(x_amz_target: XAmzTargetCreateUnreferencedMergeCommitOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateUnreferencedMergeCommitErrorBody]`
- **Error**: `CreateUnreferencedMergeCommitErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateUnreferencedMergeCommitOrStr` | `amazon_codecommit/models/enums/x_amz_target_create_unreferenced_merge_commit.py` |
| `CreateUnreferencedMergeCommitErrorBody` | `amazon_codecommit/errors/create_unreferenced_merge_commit_error.py` |

### client.operations.delete_comment_content

- **Route**: `POST /#DeleteCommentContent`
- **Auth**: `sigv4`
- **Signature**: `def delete_comment_content(x_amz_target: XAmzTargetDeleteCommentContentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteCommentContentErrorBody]`
- **Error**: `DeleteCommentContentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteCommentContentOrStr` | `amazon_codecommit/models/enums/x_amz_target_delete_comment_content.py` |
| `DeleteCommentContentErrorBody` | `amazon_codecommit/errors/delete_comment_content_error.py` |

### client.operations.delete_pull_request_approval_rule

- **Route**: `POST /#DeletePullRequestApprovalRule`
- **Auth**: `sigv4`
- **Signature**: `def delete_pull_request_approval_rule(x_amz_target: XAmzTargetDeletePullRequestApprovalRuleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePullRequestApprovalRuleErrorBody]`
- **Error**: `DeletePullRequestApprovalRuleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeletePullRequestApprovalRuleOrStr` | `amazon_codecommit/models/enums/x_amz_target_delete_pull_request_approval_rule.py` |
| `DeletePullRequestApprovalRuleErrorBody` | `amazon_codecommit/errors/delete_pull_request_approval_rule_error.py` |

### client.operations.describe_pull_request_events

- **Route**: `POST /#DescribePullRequestEvents`
- **Auth**: `sigv4`
- **Signature**: `def describe_pull_request_events(x_amz_target: XAmzTargetDescribePullRequestEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePullRequestEventsErrorBody]`
- **Error**: `DescribePullRequestEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePullRequestEventsOrStr` | `amazon_codecommit/models/enums/x_amz_target_describe_pull_request_events.py` |
| `DescribePullRequestEventsErrorBody` | `amazon_codecommit/errors/describe_pull_request_events_error.py` |

### client.operations.evaluate_pull_request_approval_rules

- **Route**: `POST /#EvaluatePullRequestApprovalRules`
- **Auth**: `sigv4`
- **Signature**: `def evaluate_pull_request_approval_rules(x_amz_target: XAmzTargetAwsCodeCommitOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, EvaluatePullRequestApprovalRulesErrorBody]`
- **Error**: `EvaluatePullRequestApprovalRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsCodeCommitOperationsApiOrStr` | `amazon_codecommit/models/enums/x_amz_target_aws_code_commit_operations_api.py` |
| `EvaluatePullRequestApprovalRulesErrorBody` | `amazon_codecommit/errors/evaluate_pull_request_approval_rules_error.py` |

### client.operations.get_blob

- **Route**: `POST /#GetBlob`
- **Auth**: `sigv4`
- **Signature**: `def get_blob(x_amz_target: XAmzTargetGetBlobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBlobErrorBody]`
- **Error**: `GetBlobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBlobOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_blob.py` |
| `GetBlobErrorBody` | `amazon_codecommit/errors/get_blob_error.py` |

### client.operations.get_blob_differences

- **Route**: `POST /#GetBlobDifferences`
- **Auth**: `sigv4`
- **Signature**: `def get_blob_differences(x_amz_target: XAmzTargetGetBlobDifferencesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBlobDifferencesErrorBody]`
- **Error**: `GetBlobDifferencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBlobDifferencesOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_blob_differences.py` |
| `GetBlobDifferencesErrorBody` | `amazon_codecommit/errors/get_blob_differences_error.py` |

### client.operations.get_comment_reactions

- **Route**: `POST /#GetCommentReactions`
- **Auth**: `sigv4`
- **Signature**: `def get_comment_reactions(x_amz_target: XAmzTargetGetCommentReactionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCommentReactionsErrorBody]`
- **Error**: `GetCommentReactionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCommentReactionsOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_comment_reactions.py` |
| `GetCommentReactionsErrorBody` | `amazon_codecommit/errors/get_comment_reactions_error.py` |

### client.operations.get_differences

- **Route**: `POST /#GetDifferences`
- **Auth**: `sigv4`
- **Signature**: `def get_differences(x_amz_target: XAmzTargetGetDifferencesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDifferencesErrorBody]`
- **Error**: `GetDifferencesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDifferencesOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_differences.py` |
| `GetDifferencesErrorBody` | `amazon_codecommit/errors/get_differences_error.py` |

### client.operations.get_folder

- **Route**: `POST /#GetFolder`
- **Auth**: `sigv4`
- **Signature**: `def get_folder(x_amz_target: XAmzTargetGetFolderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetFolderErrorBody]`
- **Error**: `GetFolderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetFolderOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_folder.py` |
| `GetFolderErrorBody` | `amazon_codecommit/errors/get_folder_error.py` |

### client.operations.get_merge_commit

- **Route**: `POST /#GetMergeCommit`
- **Auth**: `sigv4`
- **Signature**: `def get_merge_commit(x_amz_target: XAmzTargetGetMergeCommitOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetMergeCommitErrorBody]`
- **Error**: `GetMergeCommitErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetMergeCommitOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_merge_commit.py` |
| `GetMergeCommitErrorBody` | `amazon_codecommit/errors/get_merge_commit_error.py` |

### client.operations.get_merge_options

- **Route**: `POST /#GetMergeOptions`
- **Auth**: `sigv4`
- **Signature**: `def get_merge_options(x_amz_target: XAmzTargetGetMergeOptionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetMergeOptionsErrorBody]`
- **Error**: `GetMergeOptionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetMergeOptionsOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_merge_options.py` |
| `GetMergeOptionsErrorBody` | `amazon_codecommit/errors/get_merge_options_error.py` |

### client.operations.get_pull_request_approval_states

- **Route**: `POST /#GetPullRequestApprovalStates`
- **Auth**: `sigv4`
- **Signature**: `def get_pull_request_approval_states(x_amz_target: XAmzTargetGetPullRequestApprovalStatesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPullRequestApprovalStatesErrorBody]`
- **Error**: `GetPullRequestApprovalStatesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPullRequestApprovalStatesOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_pull_request_approval_states.py` |
| `GetPullRequestApprovalStatesErrorBody` | `amazon_codecommit/errors/get_pull_request_approval_states_error.py` |

### client.operations.get_pull_request_override_state

- **Route**: `POST /#GetPullRequestOverrideState`
- **Auth**: `sigv4`
- **Signature**: `def get_pull_request_override_state(x_amz_target: XAmzTargetGetPullRequestOverrideStateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPullRequestOverrideStateErrorBody]`
- **Error**: `GetPullRequestOverrideStateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPullRequestOverrideStateOrStr` | `amazon_codecommit/models/enums/x_amz_target_get_pull_request_override_state.py` |
| `GetPullRequestOverrideStateErrorBody` | `amazon_codecommit/errors/get_pull_request_override_state_error.py` |

### client.operations.list_associated_approval_rule_templates_for_repository

- **Route**: `POST /#ListAssociatedApprovalRuleTemplatesForRepository`
- **Auth**: `sigv4`
- **Signature**: `def list_associated_approval_rule_templates_for_repository(x_amz_target: XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAssociatedApprovalRuleTemplatesForRepositoryErrorBody]`
- **Error**: `ListAssociatedApprovalRuleTemplatesForRepositoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAssociatedApprovalRuleTemplatesForRepositoryOrStr` | `amazon_codecommit/models/enums/x_amz_target_list_associated_approval_rule_templates_for_repository.py` |
| `ListAssociatedApprovalRuleTemplatesForRepositoryErrorBody` | `amazon_codecommit/errors/list_associated_approval_rule_templates_for_repository_error.py` |

### client.operations.list_branches

- **Route**: `POST /#ListBranches`
- **Auth**: `sigv4`
- **Signature**: `def list_branches(x_amz_target: XAmzTargetListBranchesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBranchesErrorBody]`
- **Error**: `ListBranchesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBranchesOrStr` | `amazon_codecommit/models/enums/x_amz_target_list_branches.py` |
| `ListBranchesErrorBody` | `amazon_codecommit/errors/list_branches_error.py` |

### client.operations.list_file_commit_history

- **Route**: `POST /#ListFileCommitHistory`
- **Auth**: `sigv4`
- **Signature**: `def list_file_commit_history(x_amz_target: XAmzTargetListFileCommitHistoryOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListFileCommitHistoryErrorBody]`
- **Error**: `ListFileCommitHistoryErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListFileCommitHistoryOrStr` | `amazon_codecommit/models/enums/x_amz_target_list_file_commit_history.py` |
| `ListFileCommitHistoryErrorBody` | `amazon_codecommit/errors/list_file_commit_history_error.py` |

### client.operations.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_codecommit/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_codecommit/errors/list_tags_for_resource_error.py` |

### client.operations.merge_branches_by_fast_forward

- **Route**: `POST /#MergeBranchesByFastForward`
- **Auth**: `sigv4`
- **Signature**: `def merge_branches_by_fast_forward(x_amz_target: XAmzTargetMergeBranchesByFastForwardOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, MergeBranchesByFastForwardErrorBody]`
- **Error**: `MergeBranchesByFastForwardErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetMergeBranchesByFastForwardOrStr` | `amazon_codecommit/models/enums/x_amz_target_merge_branches_by_fast_forward.py` |
| `MergeBranchesByFastForwardErrorBody` | `amazon_codecommit/errors/merge_branches_by_fast_forward_error.py` |

### client.operations.merge_branches_by_squash

- **Route**: `POST /#MergeBranchesBySquash`
- **Auth**: `sigv4`
- **Signature**: `def merge_branches_by_squash(x_amz_target: XAmzTargetMergeBranchesBySquashOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, MergeBranchesBySquashErrorBody]`
- **Error**: `MergeBranchesBySquashErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetMergeBranchesBySquashOrStr` | `amazon_codecommit/models/enums/x_amz_target_merge_branches_by_squash.py` |
| `MergeBranchesBySquashErrorBody` | `amazon_codecommit/errors/merge_branches_by_squash_error.py` |

### client.operations.merge_branches_by_three_way

- **Route**: `POST /#MergeBranchesByThreeWay`
- **Auth**: `sigv4`
- **Signature**: `def merge_branches_by_three_way(x_amz_target: XAmzTargetMergeBranchesByThreeWayOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, MergeBranchesByThreeWayErrorBody]`
- **Error**: `MergeBranchesByThreeWayErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetMergeBranchesByThreeWayOrStr` | `amazon_codecommit/models/enums/x_amz_target_merge_branches_by_three_way.py` |
| `MergeBranchesByThreeWayErrorBody` | `amazon_codecommit/errors/merge_branches_by_three_way_error.py` |

### client.operations.merge_pull_request_by_fast_forward

- **Route**: `POST /#MergePullRequestByFastForward`
- **Auth**: `sigv4`
- **Signature**: `def merge_pull_request_by_fast_forward(x_amz_target: XAmzTargetMergePullRequestByFastForwardOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, MergePullRequestByFastForwardErrorBody]`
- **Error**: `MergePullRequestByFastForwardErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetMergePullRequestByFastForwardOrStr` | `amazon_codecommit/models/enums/x_amz_target_merge_pull_request_by_fast_forward.py` |
| `MergePullRequestByFastForwardErrorBody` | `amazon_codecommit/errors/merge_pull_request_by_fast_forward_error.py` |

### client.operations.merge_pull_request_by_squash

- **Route**: `POST /#MergePullRequestBySquash`
- **Auth**: `sigv4`
- **Signature**: `def merge_pull_request_by_squash(x_amz_target: XAmzTargetMergePullRequestBySquashOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, MergePullRequestBySquashErrorBody]`
- **Error**: `MergePullRequestBySquashErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetMergePullRequestBySquashOrStr` | `amazon_codecommit/models/enums/x_amz_target_merge_pull_request_by_squash.py` |
| `MergePullRequestBySquashErrorBody` | `amazon_codecommit/errors/merge_pull_request_by_squash_error.py` |

### client.operations.merge_pull_request_by_three_way

- **Route**: `POST /#MergePullRequestByThreeWay`
- **Auth**: `sigv4`
- **Signature**: `def merge_pull_request_by_three_way(x_amz_target: XAmzTargetMergePullRequestByThreeWayOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, MergePullRequestByThreeWayErrorBody]`
- **Error**: `MergePullRequestByThreeWayErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetMergePullRequestByThreeWayOrStr` | `amazon_codecommit/models/enums/x_amz_target_merge_pull_request_by_three_way.py` |
| `MergePullRequestByThreeWayErrorBody` | `amazon_codecommit/errors/merge_pull_request_by_three_way_error.py` |

### client.operations.override_pull_request_approval_rules

- **Route**: `POST /#OverridePullRequestApprovalRules`
- **Auth**: `sigv4`
- **Signature**: `def override_pull_request_approval_rules(x_amz_target: XAmzTargetOverridePullRequestApprovalRulesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, OverridePullRequestApprovalRulesErrorBody]`
- **Error**: `OverridePullRequestApprovalRulesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOverridePullRequestApprovalRulesOrStr` | `amazon_codecommit/models/enums/x_amz_target_override_pull_request_approval_rules.py` |
| `OverridePullRequestApprovalRulesErrorBody` | `amazon_codecommit/errors/override_pull_request_approval_rules_error.py` |

### client.operations.post_comment_for_compared_commit

- **Route**: `POST /#PostCommentForComparedCommit`
- **Auth**: `sigv4`
- **Signature**: `def post_comment_for_compared_commit(x_amz_target: XAmzTargetPostCommentForComparedCommitOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PostCommentForComparedCommitErrorBody]`
- **Error**: `PostCommentForComparedCommitErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPostCommentForComparedCommitOrStr` | `amazon_codecommit/models/enums/x_amz_target_post_comment_for_compared_commit.py` |
| `PostCommentForComparedCommitErrorBody` | `amazon_codecommit/errors/post_comment_for_compared_commit_error.py` |

### client.operations.post_comment_for_pull_request

- **Route**: `POST /#PostCommentForPullRequest`
- **Auth**: `sigv4`
- **Signature**: `def post_comment_for_pull_request(x_amz_target: XAmzTargetPostCommentForPullRequestOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PostCommentForPullRequestErrorBody]`
- **Error**: `PostCommentForPullRequestErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPostCommentForPullRequestOrStr` | `amazon_codecommit/models/enums/x_amz_target_post_comment_for_pull_request.py` |
| `PostCommentForPullRequestErrorBody` | `amazon_codecommit/errors/post_comment_for_pull_request_error.py` |

### client.operations.post_comment_reply

- **Route**: `POST /#PostCommentReply`
- **Auth**: `sigv4`
- **Signature**: `def post_comment_reply(x_amz_target: XAmzTargetPostCommentReplyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PostCommentReplyErrorBody]`
- **Error**: `PostCommentReplyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPostCommentReplyOrStr` | `amazon_codecommit/models/enums/x_amz_target_post_comment_reply.py` |
| `PostCommentReplyErrorBody` | `amazon_codecommit/errors/post_comment_reply_error.py` |

### client.operations.put_comment_reaction

- **Route**: `POST /#PutCommentReaction`
- **Auth**: `sigv4`
- **Signature**: `def put_comment_reaction(x_amz_target: XAmzTargetPutCommentReactionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutCommentReactionErrorBody]`
- **Error**: `PutCommentReactionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutCommentReactionOrStr` | `amazon_codecommit/models/enums/x_amz_target_put_comment_reaction.py` |
| `PutCommentReactionErrorBody` | `amazon_codecommit/errors/put_comment_reaction_error.py` |

### client.operations.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_codecommit/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_codecommit/errors/tag_resource_error.py` |

### client.operations.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_codecommit/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_codecommit/errors/untag_resource_error.py` |

### client.operations.update_approval_rule_template_content

- **Route**: `POST /#UpdateApprovalRuleTemplateContent`
- **Auth**: `sigv4`
- **Signature**: `def update_approval_rule_template_content(x_amz_target: XAmzTargetUpdateApprovalRuleTemplateContentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateApprovalRuleTemplateContentErrorBody]`
- **Error**: `UpdateApprovalRuleTemplateContentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateApprovalRuleTemplateContentOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_approval_rule_template_content.py` |
| `UpdateApprovalRuleTemplateContentErrorBody` | `amazon_codecommit/errors/update_approval_rule_template_content_error.py` |

### client.operations.update_approval_rule_template_description

- **Route**: `POST /#UpdateApprovalRuleTemplateDescription`
- **Auth**: `sigv4`
- **Signature**: `def update_approval_rule_template_description(x_amz_target: XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateApprovalRuleTemplateDescriptionErrorBody]`
- **Error**: `UpdateApprovalRuleTemplateDescriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateApprovalRuleTemplateDescriptionOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_approval_rule_template_description.py` |
| `UpdateApprovalRuleTemplateDescriptionErrorBody` | `amazon_codecommit/errors/update_approval_rule_template_description_error.py` |

### client.operations.update_approval_rule_template_name

- **Route**: `POST /#UpdateApprovalRuleTemplateName`
- **Auth**: `sigv4`
- **Signature**: `def update_approval_rule_template_name(x_amz_target: XAmzTargetUpdateApprovalRuleTemplateNameOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateApprovalRuleTemplateNameErrorBody]`
- **Error**: `UpdateApprovalRuleTemplateNameErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateApprovalRuleTemplateNameOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_approval_rule_template_name.py` |
| `UpdateApprovalRuleTemplateNameErrorBody` | `amazon_codecommit/errors/update_approval_rule_template_name_error.py` |

### client.operations.update_default_branch

- **Route**: `POST /#UpdateDefaultBranch`
- **Auth**: `sigv4`
- **Signature**: `def update_default_branch(x_amz_target: XAmzTargetUpdateDefaultBranchOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDefaultBranchErrorBody]`
- **Error**: `UpdateDefaultBranchErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDefaultBranchOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_default_branch.py` |
| `UpdateDefaultBranchErrorBody` | `amazon_codecommit/errors/update_default_branch_error.py` |

### client.operations.update_pull_request_approval_rule_content

- **Route**: `POST /#UpdatePullRequestApprovalRuleContent`
- **Auth**: `sigv4`
- **Signature**: `def update_pull_request_approval_rule_content(x_amz_target: XAmzTargetUpdatePullRequestApprovalRuleContentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePullRequestApprovalRuleContentErrorBody]`
- **Error**: `UpdatePullRequestApprovalRuleContentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePullRequestApprovalRuleContentOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_pull_request_approval_rule_content.py` |
| `UpdatePullRequestApprovalRuleContentErrorBody` | `amazon_codecommit/errors/update_pull_request_approval_rule_content_error.py` |

### client.operations.update_pull_request_approval_state

- **Route**: `POST /#UpdatePullRequestApprovalState`
- **Auth**: `sigv4`
- **Signature**: `def update_pull_request_approval_state(x_amz_target: XAmzTargetUpdatePullRequestApprovalStateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePullRequestApprovalStateErrorBody]`
- **Error**: `UpdatePullRequestApprovalStateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePullRequestApprovalStateOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_pull_request_approval_state.py` |
| `UpdatePullRequestApprovalStateErrorBody` | `amazon_codecommit/errors/update_pull_request_approval_state_error.py` |

### client.operations.update_pull_request_description

- **Route**: `POST /#UpdatePullRequestDescription`
- **Auth**: `sigv4`
- **Signature**: `def update_pull_request_description(x_amz_target: XAmzTargetUpdatePullRequestDescriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePullRequestDescriptionErrorBody]`
- **Error**: `UpdatePullRequestDescriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePullRequestDescriptionOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_pull_request_description.py` |
| `UpdatePullRequestDescriptionErrorBody` | `amazon_codecommit/errors/update_pull_request_description_error.py` |

### client.operations.update_pull_request_status

- **Route**: `POST /#UpdatePullRequestStatus`
- **Auth**: `sigv4`
- **Signature**: `def update_pull_request_status(x_amz_target: XAmzTargetUpdatePullRequestStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePullRequestStatusErrorBody]`
- **Error**: `UpdatePullRequestStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePullRequestStatusOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_pull_request_status.py` |
| `UpdatePullRequestStatusErrorBody` | `amazon_codecommit/errors/update_pull_request_status_error.py` |

### client.operations.update_pull_request_title

- **Route**: `POST /#UpdatePullRequestTitle`
- **Auth**: `sigv4`
- **Signature**: `def update_pull_request_title(x_amz_target: XAmzTargetUpdatePullRequestTitleOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePullRequestTitleErrorBody]`
- **Error**: `UpdatePullRequestTitleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePullRequestTitleOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_pull_request_title.py` |
| `UpdatePullRequestTitleErrorBody` | `amazon_codecommit/errors/update_pull_request_title_error.py` |

### client.operations.update_repository_description

- **Route**: `POST /#UpdateRepositoryDescription`
- **Auth**: `sigv4`
- **Signature**: `def update_repository_description(x_amz_target: XAmzTargetUpdateRepositoryDescriptionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRepositoryDescriptionErrorBody]`
- **Error**: `UpdateRepositoryDescriptionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRepositoryDescriptionOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_repository_description.py` |
| `UpdateRepositoryDescriptionErrorBody` | `amazon_codecommit/errors/update_repository_description_error.py` |

### client.operations.update_repository_encryption_key

- **Route**: `POST /#UpdateRepositoryEncryptionKey`
- **Auth**: `sigv4`
- **Signature**: `def update_repository_encryption_key(x_amz_target: XAmzTargetUpdateRepositoryEncryptionKeyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRepositoryEncryptionKeyErrorBody]`
- **Error**: `UpdateRepositoryEncryptionKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRepositoryEncryptionKeyOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_repository_encryption_key.py` |
| `UpdateRepositoryEncryptionKeyErrorBody` | `amazon_codecommit/errors/update_repository_encryption_key_error.py` |

### client.operations.update_repository_name

- **Route**: `POST /#UpdateRepositoryName`
- **Auth**: `sigv4`
- **Signature**: `def update_repository_name(x_amz_target: XAmzTargetUpdateRepositoryNameOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRepositoryNameErrorBody]`
- **Error**: `UpdateRepositoryNameErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateRepositoryNameOrStr` | `amazon_codecommit/models/enums/x_amz_target_update_repository_name.py` |
| `UpdateRepositoryNameErrorBody` | `amazon_codecommit/errors/update_repository_name_error.py` |

