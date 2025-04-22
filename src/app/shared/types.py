from __future__ import annotations

from typing import Annotated

from pydantic import (
    StringConstraints,
)

RequiredStr = Annotated[str, StringConstraints(min_length=1)]
