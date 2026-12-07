from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BlobMetadata(SdkBaseModel):
    blob_id: Optional[str] = Field(default=UNSET, alias="blobId")
    """The full ID of the blob."""

    path: Optional[str] = UNSET
    """The path to the blob and associated file name, if any."""

    mode: Optional[str] = UNSET
    """The file mode permissions of the blob. File mode permission codes include: 100644 indicates read/write 100755
    indicates read/write/execute 160000 indicates a submodule 120000 indicates a symlink"""


class BlobMetadataDict(TypedDict):
    blob_id: NotRequired[str]
    path: NotRequired[str]
    mode: NotRequired[str]
