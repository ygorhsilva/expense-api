# Expense API

An expense-tracking API: create, list, update and delete expenses, get a monthly report by category, and convert an expense to another currency. Each expense has `id`, `amount` (greater than zero), `description`, `category`, `date` and `currency` (default BRL).

Planned stack: FastAPI, Pydantic, PostgreSQL, SQLAlchemy, Alembic, Docker and pytest.

## Routes

| Method | Route | Description |
| --- | --- | --- |
| GET | `/health` | Checks that the API is up |
| POST | `/expenses` | Creates an expense |
| GET | `/expenses` | Lists expenses, with optional filters by category, month and year |
| GET | `/expenses/{id}` | Returns one expense |
| PUT | `/expenses/{id}` | Updates an expense |
| DELETE | `/expenses/{id}` | Deletes an expense |
| GET | `/reports/monthly` | Total per category for a given month |
| GET | `/expenses/{id}/converted` | Expense amount in another currency (calls an external HTTP API) |

## Running locally

Work in progress. The commands will go here from step 2 onward.