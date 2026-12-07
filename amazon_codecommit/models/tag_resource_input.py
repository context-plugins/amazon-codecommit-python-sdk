from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource to which you want to add or update tags."""

    tags: dict[str, str]
    """The key-value pair to use when tagging this repository."""


class TagResourceInputDict(TypedDict):
    resource_arn: str
    tags: dict[str, str]
