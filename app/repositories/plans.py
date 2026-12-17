class PlanRepository:
    """In memory until the database (Session 5)."""

    def __init__(self):
        self.items: dict[str, dict] = {}
