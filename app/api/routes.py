from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, Request, UploadFile

from app.api.schemas import ChatIn, ChatOut, PlanIn, PlanOut
from app.services.assistant import AssistantService
from app.services.documents import DocumentService
from app.services.plans import PlanService

router = APIRouter()


def get_assistant(request: Request) -> AssistantService:
    return request.app.state.assistant


def get_plans(request: Request) -> PlanService:
    return request.app.state.plans


@router.get("/health")
def health():
    return {"status": "ok"}


@router.post("/chat", response_model=ChatOut)
def chat(body: ChatIn, assistant: Annotated[AssistantService, Depends(get_assistant)]):
    return ChatOut(answer=assistant.answer(body.question))


@router.post("/study-plans", response_model=PlanOut, status_code=201)
def create_plan(body: PlanIn, plans: Annotated[PlanService, Depends(get_plans)]):
    return plans.create(body.subject, body.exam_date, body.topics)


@router.get("/study-plans/{plan_id}", response_model=PlanOut)
def get_plan(plan_id: UUID, plans: Annotated[PlanService, Depends(get_plans)]):
    return plans.get(str(plan_id))


def get_documents(request: Request) -> DocumentService:
    return request.app.state.documents


@router.post("/documents", status_code=201)
async def upload(file: UploadFile, docs: Annotated[DocumentService, Depends(get_documents)]):
    return docs.ingest(file.filename, await file.read(docs.max_bytes + 1))
