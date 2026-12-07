from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchDisassociateApprovalRuleTemplateFromRepositoriesError(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository where the association with the template was not able to be removed."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """An error code that specifies whether the repository name was not valid or not found."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """An error message that provides details about why the repository name was either not found or not valid."""


class BatchDisassociateApprovalRuleTemplateFromRepositoriesErrorDict(TypedDict):
    repository_name: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
