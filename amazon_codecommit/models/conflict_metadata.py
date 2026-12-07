from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .file_modes import FileModes, FileModesDict
from .file_sizes import FileSizes, FileSizesDict
from .is_binary_file import IsBinaryFile, IsBinaryFileDict
from .merge_operations import MergeOperations, MergeOperationsDict
from .object_types import ObjectTypes, ObjectTypesDict


class ConflictMetadata(SdkBaseModel):
    file_path: Optional[str] = Field(default=UNSET, alias="filePath")
    """The path of the file that contains conflicts."""

    file_sizes: Optional[FileSizes] = Field(default=UNSET, alias="fileSizes")
    file_modes: Optional[FileModes] = Field(default=UNSET, alias="fileModes")
    object_types: Optional[ObjectTypes] = Field(default=UNSET, alias="objectTypes")
    number_of_conflicts: Optional[int] = Field(default=UNSET, alias="numberOfConflicts")
    """The number of conflicts, including both hunk conflicts and metadata conflicts."""

    is_binary_file: Optional[IsBinaryFile] = Field(default=UNSET, alias="isBinaryFile")
    content_conflict: Optional[bool] = Field(default=UNSET, alias="contentConflict")
    """A boolean value indicating whether there are conflicts in the content of a file."""

    file_mode_conflict: Optional[bool] = Field(default=UNSET, alias="fileModeConflict")
    """A boolean value indicating whether there are conflicts in the file mode of a file."""

    object_type_conflict: Optional[bool] = Field(default=UNSET, alias="objectTypeConflict")
    """A boolean value (true or false) indicating whether there are conflicts between the branches in the object type of
    a file, folder, or submodule."""

    merge_operations: Optional[MergeOperations] = Field(default=UNSET, alias="mergeOperations")


class ConflictMetadataDict(TypedDict):
    file_path: NotRequired[str]
    file_sizes: NotRequired[FileSizesDict]
    file_modes: NotRequired[FileModesDict]
    object_types: NotRequired[ObjectTypesDict]
    number_of_conflicts: NotRequired[int]
    is_binary_file: NotRequired[IsBinaryFileDict]
    content_conflict: NotRequired[bool]
    file_mode_conflict: NotRequired[bool]
    object_type_conflict: NotRequired[bool]
    merge_operations: NotRequired[MergeOperationsDict]
