from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchDescribeMergeConflictsError(SdkBaseModel):
    file_path: str = Field(alias="filePath")
    """The path to the file."""

    exception_name: str = Field(alias="exceptionName")
    """The name of the exception."""

    message: str
    """The message provided by the exception."""


class BatchDescribeMergeConflictsErrorDict(TypedDict):
    file_path: str
    exception_name: str
    message: str
