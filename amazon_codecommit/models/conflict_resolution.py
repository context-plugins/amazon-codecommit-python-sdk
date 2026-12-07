from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_file_entry import DeleteFileEntry, DeleteFileEntryDict
from .replace_content_entry import ReplaceContentEntry, ReplaceContentEntryDict
from .set_file_mode_entry import SetFileModeEntry, SetFileModeEntryDict


class ConflictResolution(SdkBaseModel):
    replace_contents: Optional[list[ReplaceContentEntry]] = Field(default=UNSET, alias="replaceContents")
    """Files to have content replaced as part of the merge conflict resolution."""

    delete_files: Optional[list[DeleteFileEntry]] = Field(default=UNSET, alias="deleteFiles")
    """Files to be deleted as part of the merge conflict resolution."""

    set_file_modes: Optional[list[SetFileModeEntry]] = Field(default=UNSET, alias="setFileModes")
    """File modes that are set as part of the merge conflict resolution."""


class ConflictResolutionDict(TypedDict):
    replace_contents: NotRequired[list[ReplaceContentEntryDict]]
    delete_files: NotRequired[list[DeleteFileEntryDict]]
    set_file_modes: NotRequired[list[SetFileModeEntryDict]]
