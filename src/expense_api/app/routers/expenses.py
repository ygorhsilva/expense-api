from fastapi import APIRouter, HTTPException

from app.schemas import ExpenseCreate, ExpenseRead

router = APIRouter(prefix="/expenses", tags=["expenses"])

expenses_db: dict[int, ExpenseRead] = {}


@router.post("", response_model=ExpenseRead, status_code=201)
def create_expense(data: ExpenseCreate):
    new_id = max(expenses_db, default=0) + 1
    expense = ExpenseRead(id=new_id, **data.model_dump())
    expenses_db[new_id] = expense
    return expense


@router.get("", response_model=list[ExpenseRead])
def list_expenses():
    return list(expenses_db.values())


@router.get("/{expense_id}", response_model=ExpenseRead)
def get_expense(expense_id: int):
    expense = expenses_db.get(expense_id)
    if expense is None:
        raise HTTPException(status_code=404, detail="Expense not found")
    return expense


@router.put("/{expense_id}", response_model=ExpenseRead)
def update_expense(expense_id: int, data: ExpenseCreate):
    if expense_id not in expenses_db:
        raise HTTPException(status_code=404, detail="Expense not found")
    expense = ExpenseRead(id=expense_id, **data.model_dump())
    expenses_db[expense_id] = expense
    return expense
    

@router.delete("/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    if expense_id not in expenses_db:
        raise HTTPException(status_code=404, detail="Expense not found")
    del expenses_db[expense_id]
