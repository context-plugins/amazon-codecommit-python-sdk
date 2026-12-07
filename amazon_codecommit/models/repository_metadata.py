from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RepositoryMetadata(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The ID of the Amazon Web Services account associated with the repository."""

    repository_id: Optional[str] = Field(default=UNSET, alias="repositoryId")
    """The ID of the repository."""

    repository_name: Optional[str] = Field(default=UNSET, alias="repositoryName")
    """The repository's name."""

    repository_description: Optional[str] = Field(default=UNSET, alias="repositoryDescription")
    """A comment or description about the repository."""

    default_branch: Optional[str] = Field(default=UNSET, alias="defaultBranch")
    """The repository's default branch name."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDate")
    """The date and time the repository was last modified, in timestamp format."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationDate")
    """The date and time the repository was created, in timestamp format."""

    clone_url_http: Optional[str] = Field(default=UNSET, alias="cloneUrlHttp")
    """The URL to use for cloning the repository over HTTPS."""

    clone_url_ssh: Optional[str] = Field(default=UNSET, alias="cloneUrlSsh")
    """The URL to use for cloning the repository over SSH."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The Amazon Resource Name (ARN) of the repository."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """The ID of the Key Management Service encryption key used to encrypt and decrypt the repository."""


class RepositoryMetadataDict(TypedDict):
    account_id: NotRequired[str]
    repository_id: NotRequired[str]
    repository_name: NotRequired[str]
    repository_description: NotRequired[str]
    default_branch: NotRequired[str]
    last_modified_date: NotRequired[RFC3339DateTime]
    creation_date: NotRequired[RFC3339DateTime]
    clone_url_http: NotRequired[str]
    clone_url_ssh: NotRequired[str]
    arn: NotRequired[str]
    kms_key_id: NotRequired[str]
