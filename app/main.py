from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.routes import router
from app.store import seed, store


@asynccontextmanager
async def lifespan(_: FastAPI):
    seed(store)
    yield


app = FastAPI(title="codingdojoiapython", lifespan=lifespan)
app.include_router(router)
