class AppError(Exception):
    code = "app_error"
    status = 400

    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class LLMError(AppError):
    code, status = "llm_error", 502
