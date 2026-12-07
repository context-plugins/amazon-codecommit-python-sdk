from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_mode_aws_code_commit_operations_api import FileModeAwsCodeCommitOperationsApiOrStr
from .enums.replacement_type import ReplacementTypeOrStr


class ReplaceContentEntry(SdkBaseModel):
    file_path: str = Field(alias="filePath")
    """The path of the conflicting file."""

    replacement_type: ReplacementTypeOrStr = Field(alias="replacementType")
    """The replacement type to use when determining how to resolve the conflict."""

    content: Optional[str] = UNSET
    """The base-64 encoded content to use when the replacement type is USE_NEW_CONTENT."""

    file_mode: Optional[FileModeAwsCodeCommitOperationsApiOrStr] = Field(default=UNSET, alias="fileMode")
    """The file mode to apply during conflict resoltion."""


class ReplaceContentEntryDict(TypedDict):
    file_path: str
    replacement_type: ReplacementTypeOrStr
    content: NotRequired[str]
    file_mode: NotRequired[FileModeAwsCodeCommitOperationsApiOrStr]
