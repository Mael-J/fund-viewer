from typing import Annotated

import mstarpy as ms
from fastapi import Depends, Request


def get_mstar_session(request: Request):
    return request.app.state.mstar_session


MstarSession = Annotated[
    ms.MorningstarSession,
    Depends(get_mstar_session)
]