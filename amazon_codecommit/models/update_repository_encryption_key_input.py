from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateRepositoryEncryptionKeyInput(SdkBaseModel):
    repository_name: str = Field(alias="repositoryName")
    """The name of the repository for which you want to update the KMS encryption key used to encrypt and decrypt the
    repository."""

    kms_key_id: str = Field(alias="kmsKeyId")
    """The ID of the encryption key. You can view the ID of an encryption key in the KMS console, or use the KMS APIs to
    programmatically retrieve a key ID. For more information about acceptable values for keyID, see KeyId in the Decrypt
    API description in the Key Management Service API Reference."""


class UpdateRepositoryEncryptionKeyInputDict(TypedDict):
    repository_name: str
    kms_key_id: str
