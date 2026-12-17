"""Study plan rules. Knows nothing about HTTP."""
import uuid
from datetime import date, timedelta

from app.core.errors import ConflictError, NotFoundError, RuleViolation
from app.repositories.plans import PlanRepository


class PlanService:
    def __init__(self, plans: PlanRepository):
        self._plans = plans

    def create(self, subject: str, exam_date: date, topics: list[str]) -> dict:
        days = (exam_date - date.today()).days
        if days < 2:
            raise RuleViolation("The exam must be at least 2 days away: one day to study, one to review")
        if any(p["subject"].lower() == subject.lower() for p in self._plans.items.values()):
            raise ConflictError(f"There is already a plan for {subject}")
        study_days = days - 1  # the last day before the exam is for review
        schedule = [{"date": (date.today() + timedelta(days=i + 1)).isoformat(),
                     "topics": topics[i * len(topics) // study_days:(i + 1) * len(topics) // study_days]}
                    for i in range(study_days)]
        schedule = [d for d in schedule if d["topics"]]
        schedule.append({"date": (exam_date - timedelta(days=1)).isoformat(), "topics": ["مراجعة شاملة"]})
        plan = {"plan_id": str(uuid.uuid4()), "subject": subject,
                "exam_date": exam_date.isoformat(), "schedule": schedule}
        self._plans.items[plan["plan_id"]] = plan
        return plan

    def get(self, plan_id: str) -> dict:
        if plan_id not in self._plans.items:
            raise NotFoundError(f"No plan {plan_id}")
        return self._plans.items[plan_id]
