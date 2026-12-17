from contextlib import asynccontextmanager

import mstarpy as ms
from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI):

    # Create Morningstar session
    app.state.mstar_session = ms.MorningstarSession()

    yield

    # Cleanup
    app.state.mstar_session = None