from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Evaluation(SdkBaseModel):
    approved: Optional[bool] = UNSET
    """Whether the state of the pull request is approved."""

    overridden: Optional[bool] = UNSET
    """Whether the approval rule requirements for the pull request have been overridden and no longer need to be met."""

    approval_rules_satisfied: Optional[list[str]] = Field(default=UNSET, alias="approvalRulesSatisfied")
    """The names of the approval rules that have had their conditions met."""

    approval_rules_not_satisfied: Optional[list[str]] = Field(default=UNSET, alias="approvalRulesNotSatisfied")
    """The names of the approval rules that have not had their conditions met."""


class EvaluationDict(TypedDict):
    approved: NotRequired[bool]
    overridden: NotRequired[bool]
    approval_rules_satisfied: NotRequired[list[str]]
    approval_rules_not_satisfied: NotRequired[list[str]]
