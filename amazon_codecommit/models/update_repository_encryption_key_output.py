from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateRepositoryEncryptionKeyOutput(SdkBaseModel):
    repository_id: Optional[str] = Field(default=UNSET, alias="repositoryId")
    """The ID of the repository."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ID of the encryption key."""

    original_kms_key_id: Optional[str] = Field(default=UNSET, alias="originalKmsKeyId")
    """The ID of the encryption key formerly used to encrypt and decrypt the repository."""


class UpdateRepositoryEncryptionKeyOutputDict(TypedDict):
    repository_id: NotRequired[str]
    kms_key_id: NotRequired[str]
    original_kms_key_id: NotRequired[str]
