from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BatchGetRepositoriesInput(SdkBaseModel):
    repository_names: list[str] = Field(alias="repositoryNames")
    """The names of the repositories to get information about. The length constraint limit is for each string in the
    array. The array itself can be empty."""


class BatchGetRepositoriesInputDict(TypedDict):
    repository_names: list[str]
