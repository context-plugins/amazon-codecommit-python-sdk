from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .batch_associate_approval_rule_template_with_repositories_error import (
    BatchAssociateApprovalRuleTemplateWithRepositoriesError,
    BatchAssociateApprovalRuleTemplateWithRepositoriesErrorDict,
)


class BatchAssociateApprovalRuleTemplateWithRepositoriesOutput(SdkBaseModel):
    associated_repository_names: list[str] = Field(alias="associatedRepositoryNames")
    """A list of names of the repositories that have been associated with the template."""

    errors: list[BatchAssociateApprovalRuleTemplateWithRepositoriesError]
    """A list of any errors that might have occurred while attempting to create the association between the template and
    the repositories."""


class BatchAssociateApprovalRuleTemplateWithRepositoriesOutputDict(TypedDict):
    associated_repository_names: list[str]
    errors: list[BatchAssociateApprovalRuleTemplateWithRepositoriesErrorDict]
