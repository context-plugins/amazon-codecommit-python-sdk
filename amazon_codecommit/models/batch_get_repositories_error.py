from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error_code import ErrorCodeOrStr


class BatchGetRepositoriesError(SdkBaseModel):
    repository_id: Optional[str] = Field(default=UNSET, alias="repositoryId")
    """The ID of a repository that either could not be found or was not in a valid state."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The name of a repository that either could not be found or was not in a valid state."""

    error_code: Optional[ErrorCodeOrStr] = Field(default=UNSET, alias="errorCode")
    """An error code that specifies the type of failure."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """An error message that provides detail about why the repository either was not found or was not in a valid
    state."""


class BatchGetRepositoriesErrorDict(TypedDict):
    repository_id: NotRequired[str]
    repository_name: NotRequired[str]
    error_code: NotRequired[ErrorCodeOrStr]
    error_message: NotRequired[str]
