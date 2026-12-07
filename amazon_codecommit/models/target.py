from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Target(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository that contains the pull request."""

    source_reference: str = Field(alias="sourceReference")
    """The branch of the repository that contains the changes for the pull request. Also known as the source branch."""

    destination_reference: Optional[str] = Field(default=UNSET, alias="destinationReference")
    """The branch of the repository where the pull request changes are merged. Also known as the destination branch."""


class TargetDict(TypedDict):
    repository_name: str
    source_reference: str
    destination_reference: NotRequired[str]
