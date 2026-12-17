# Session 3: API contracts and validation

## Contract first
Every endpoint and every way it can end (201, 404, 409, 422) is written in the RFC before code.

## Four problems, four solutions
1. Only one person on one keyboard could ask: HTTP endpoints (POST /chat, GET /doctors, POST /appointments).
2. Bad input like code "abc" or time 18:30: Pydantic schemas, 422 stops it at the door before code runs.
3. Every error had a different shape: AppError, one JSON shape with a code and a message.
4. Booking rules scattered in routes: the service knows the rules, routes stay thin.

## Numbers
- 10 things broken on purpose.
- 422 when input is wrong.
- 1 shape for all errors.

Services are built once in lifespan and passed with Depends.
Key idea: write down every way it can end.
