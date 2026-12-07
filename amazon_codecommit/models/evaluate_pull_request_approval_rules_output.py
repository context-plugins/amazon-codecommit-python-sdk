from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .evaluation import Evaluation, EvaluationDict


class EvaluatePullRequestApprovalRulesOutput(SdkBaseModel):
    evaluation: Evaluation


class EvaluatePullRequestApprovalRulesOutputDict(TypedDict):
    evaluation: EvaluationDict
