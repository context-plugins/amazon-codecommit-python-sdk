from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchAssociateApprovalRuleTemplateWithRepositoriesError(SdkBaseModel):
    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of the repository where the association was not made."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """An error code that specifies whether the repository name was not valid or not found."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """An error message that provides details about why the repository name was not found or not valid."""


class BatchAssociateApprovalRuleTemplateWithRepositoriesErrorDict(TypedDict):
    repository_name: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
