from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.file_mode_aws_code_commit_file_api import FileModeAwsCodeCommitFileApiOrStr


class GetFileOutput(SdkBaseModel):
    commit_id: str = Field(alias="commitId")
    """The full commit ID of the commit that contains the content returned by GetFile."""

    blob_id: str = Field(alias="blobId")
    """The blob ID of the object that represents the file content."""

    file_path: str = Field(alias="filePath")
    """The fully qualified path to the specified file. Returns the name and extension of the file."""

    file_mode: FileModeAwsCodeCommitFileApiOrStr = Field(alias="fileMode")
    """The extrapolated file mode permissions of the blob. Valid values include strings such as EXECUTABLE and not
    numeric values. The file mode permissions returned by this API are not the standard file mode permission values,
    such as 100644, but rather extrapolated values. See the supported return values."""

    file_size: int = Field(alias="fileSize")
    """The size of the contents of the file, in bytes."""

    file_content: str = Field(alias="fileContent")
    """The base-64 encoded binary data object that represents the content of the file."""


class GetFileOutputDict(TypedDict):
    commit_id: str
    blob_id: str
    file_path: str
    file_mode: FileModeAwsCodeCommitFileApiOrStr
    file_size: int
    file_content: str
