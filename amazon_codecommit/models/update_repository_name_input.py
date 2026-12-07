from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateRepositoryNameInput(SdkBaseModel):
    old_name: str = Field(alias="oldName")
    """The current name of the repository."""

    new_name: str = Field(alias="newName")
    """The new name for the repository."""


class UpdateRepositoryNameInputDict(TypedDict):
    old_name: str
    new_name: str
