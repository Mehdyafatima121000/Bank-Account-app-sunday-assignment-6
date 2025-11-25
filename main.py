from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Fake in-memory database
bank_db = {
    "Ana": {"pin": 1234, "bank_balance": 5000},
    "Fatima": {"pin": 2222, "bank_balance": 3000},
    "Dya": {"pin": 3333, "bank_balance": 7000}
}

class AuthRequest(BaseModel):
    name: str
    pin_number: int

class TransactionRequest(BaseModel):
    name: str
    amount: float
    pin_number: int

class TransferRequest(BaseModel):
    sender: str
    recipient: str
    amount: float
    pin_number: int


# ------------------ AUTHENTICATE -------------------
@app.post("/authenticate")
def authenticate_user(data: AuthRequest):
    user = bank_db.get(data.name)

    if not user:
        return {"error": "User does not exist"}

    if user["pin"] != data.pin_number:
        return {"error": "Incorrect PIN"}

    return {
        "message": "Login Successful",
        "name": data.name,
        "bank_balance": user["bank_balance"]
    }


# ------------------ DEPOSIT -------------------
@app.post("/deposit")
def deposit_money(data: TransactionRequest):
    user = bank_db.get(data.name)

    if not user:
        return {"error": "User does not exist"}

    if user["pin"] != data.pin_number:
        return {"error": "Incorrect PIN"}

    user["bank_balance"] += data.amount

    return {
        "message": "Deposit Successful",
        "name": data.name,
        "new_balance": user["bank_balance"]
    }


# ------------------ WITHDRAW -------------------
@app.post("/withdraw")
def withdraw_money(data: TransactionRequest):
    user = bank_db.get(data.name)

    if not user:
        return {"error": "User does not exist"}

    if user["pin"] != data.pin_number:
        return {"error": "Incorrect PIN"}

    if user["bank_balance"] < data.amount:
        return {"error": "Insufficient balance"}

    user["bank_balance"] -= data.amount

    return {
        "message": "Withdraw Successful",
        "name": data.name,
        "new_balance": user["bank_balance"]
    }


# ------------------ TRANSFER -------------------
@app.post("/transfer")
def transfer_money(data: TransferRequest):
    sender = bank_db.get(data.sender)
    receiver = bank_db.get(data.recipient)

    if not sender:
        return {"error": "Sender does not exist"}

    if not receiver:
        return {"error": "Recipient does not exist"}

    if sender["pin"] != data.pin_number:
        return {"error": "Incorrect PIN"}

    if sender["bank_balance"] < data.amount:
        return {"error": "Insufficient balance"}

    sender["bank_balance"] -= data.amount
    receiver["bank_balance"] += data.amount

    return {
        "message": "Transfer Successful",
        "from": data.sender,
        "to": data.recipient,
        "amount": data.amount,
        "sender_new_balance": sender["bank_balance"]
    }
