from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateRepositoryDescriptionInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository to set or change the comment or description for."""

    repository_description: Optional[str] = Field(default=UNSET, alias="repositoryDescription")
    """The new comment or description for the specified repository. Repository descriptions are limited to 1,000
    characters."""


class UpdateRepositoryDescriptionInputDict(TypedDict):
    repository_name: str
    repository_description: NotRequired[str]
