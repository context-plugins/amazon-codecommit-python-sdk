from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagResourceInput(SdkBaseModel):
    resource_arn: str = Field(alias="resourceArn")
    """The Amazon Resource Name (ARN) of the resource to which you want to remove tags."""

    tag_keys: list[str] = Field(alias="tagKeys")
    """The tag key for each tag that you want to remove from the resource."""


class UntagResourceInputDict(TypedDict):
    resource_arn: str
    tag_keys: list[str]
