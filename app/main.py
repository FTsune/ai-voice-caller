from fastapi import FastAPI

from .api.llm.router import router as llm_router
from .api.telecom.router import router as telecom_router
from .config.logging import setup_logging

setup_logging()

app = FastAPI()

app.include_router(telecom_router, prefix="/telecom", tags=["Telecom"])
app.include_router(llm_router, prefix="/llm", tags=["LLM"])


@app.get("/")
def get_root():
    return {"Hello": "World"}
