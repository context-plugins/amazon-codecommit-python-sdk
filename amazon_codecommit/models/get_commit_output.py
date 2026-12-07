from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .commit import Commit, CommitDict


class GetCommitOutput(SdkBaseModel):
    commit: Commit


class GetCommitOutputDict(TypedDict):
    commit: CommitDict
