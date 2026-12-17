class AppError(Exception):
    code = "app_error"
    status = 400

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class LLMError(AppError):
    code, status = "llm_error", 502


class NotFoundError(AppError):
    code, status = "not_found", 404


class ConflictError(AppError):
    code, status = "conflict", 409


class RuleViolation(AppError):
    code, status = "rule_violation", 422


class UploadRejected(AppError):
    code = "upload_rejected"

    def __init__(self, message: str, status: int = 422):
        super().__init__(message)
        self.status = status
