from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BatchGetCommitsError(SdkBaseModel):
    commit_id: Optional[str] = Field(default=UNSET, alias="commitId")
    """A commit ID that either could not be found or was not in a valid format."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """An error code that specifies whether the commit ID was not valid or not found."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """An error message that provides detail about why the commit ID either was not found or was not valid."""


class BatchGetCommitsErrorDict(TypedDict):
    commit_id: NotRequired[str]
    error_code: NotRequired[str]
    error_message: NotRequired[str]
