# free signals: https://194-242-56-10.sslip.io/m/gh
from __future__ import annotations
from pydantic import BaseModel


class ShadowSignalOut(BaseModel):
    name: str
    value: str | None = None
    would_score: int = 0
    reason: str = ""
    available: bool = True

