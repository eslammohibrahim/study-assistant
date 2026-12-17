from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.errors import register_error_handlers
from app.api.routes import router
from app.core.config import get_settings
from app.core.logging import setup_logging
from app.providers.llm import LLMProvider
from app.repositories.plans import PlanRepository
from app.services.assistant import AssistantService
from app.services.plans import PlanService


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = get_settings()
    setup_logging(settings.log_level)
    app.state.assistant = AssistantService(LLMProvider(settings), settings.docs_dir)
    app.state.plans = PlanService(PlanRepository())
    yield


app = FastAPI(title="Study Assistant", lifespan=lifespan)
register_error_handlers(app)
app.include_router(router)
