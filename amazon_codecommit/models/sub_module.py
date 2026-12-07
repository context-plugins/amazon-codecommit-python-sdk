from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SubModule(SdkBaseModel):
    commit_id: Optional[str] = Field(default=UNSET, alias="commitId")
    """The commit ID that contains the reference to the submodule."""

    absolute_path: Optional[str] = Field(default=UNSET, alias="absolutePath")
    """The fully qualified path to the folder that contains the reference to the submodule."""

    relative_path: Optional[str] = Field(default=UNSET, alias="relativePath")
    """The relative path of the submodule from the folder where the query originated."""


class SubModuleDict(TypedDict):
    commit_id: NotRequired[str]
    absolute_path: NotRequired[str]
    relative_path: NotRequired[str]
