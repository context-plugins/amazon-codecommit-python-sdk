from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OverrideStatusOverridePullRequestApprovalRulesInput(str, Enum):
    """Whether you want to set aside approval rule requirements for the pull request (OVERRIDE) or revoke a previous
    override and apply approval rule requirements (REVOKE). REVOKE status is not stored."""

    OVERRIDE = "OVERRIDE"
    REVOKE = "REVOKE"

    __str__ = str.__str__


OverrideStatusOverridePullRequestApprovalRulesInputOrStr: TypeAlias = Annotated[
    OverrideStatusOverridePullRequestApprovalRulesInput | str,
    open_enum_validator(OverrideStatusOverridePullRequestApprovalRulesInput),
]
