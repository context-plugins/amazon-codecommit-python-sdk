from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_disassociate_approval_rule_template_from_repositories_error import (
    BatchDisassociateApprovalRuleTemplateFromRepositoriesError,
    BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorDict,
)


class BatchDisassociateApprovalRuleTemplateFromRepositoriesOutput(SdkBaseModel):
    disassociated_repository_names: list[str] = Field(alias="disassociatedRepositoryNames")
    """A list of repository names that have had their association with the template removed."""

    errors: list[BatchDisassociateApprovalRuleTemplateFromRepositoriesError]
    """A list of any errors that might have occurred while attempting to remove the association between the template and
    the repositories."""


class BatchDisassociateApprovalRuleTemplateFromRepositoriesOutputDict(TypedDict):
    disassociated_repository_names: list[str]
    errors: list[BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorDict]
