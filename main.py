from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# In-memory database for bank accounts
# In a real application, this would be a proper database
accounts = {
    "Ali": {"pin_number": "1234", "bank_balance": 1000.0},
    "Rayyan": {"pin_number": "5678", "bank_balance": 500.0},
    "Umar": {"pin_number": "9999", "bank_balance": 2000.0},
}

class AuthRequest(BaseModel):
    name: str
    pin_number: str

class TransferRequest(BaseModel):
    sender_name: str
    pin_number: str
    receipents_name: str
    amount: float

@app.post("/authenticate")
async def authenticate(auth_request: AuthRequest):
    account = accounts.get(auth_request.name)
    if not account or account["pin_number"] != auth_request.pin_number:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"message": "Authentication successful", "account_holder": auth_request.name, "bank_balance": account["bank_balance"]}

@app.post("/bank-transfer")
async def bank_transfer(transfer_request: TransferRequest):
    sender_account = accounts.get(transfer_request.sender_name)
    if not sender_account or sender_account["pin_number"] != transfer_request.pin_number:
        raise HTTPException(status_code=401, detail="Invalid sender credentials")

    if sender_account["bank_balance"] < transfer_request.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    receipent_account = accounts.get(transfer_request.receipents_name)
    if not receipent_account:
        raise HTTPException(status_code=404, detail="Recipient account not found")

    if transfer_request.amount <= 0:
        raise HTTPException(status_code=400, detail="Transfer amount must be positive")

    sender_account["bank_balance"] -= transfer_request.amount
    receipent_account["bank_balance"] += transfer_request.amount

    return {
        "message": "Transfer successful",
        "sender_name": transfer_request.sender_name,
        "new_sender_balance": sender_account["bank_balance"],
        "receipents_name": transfer_request.receipents_name,
        "new_receipent_balance": receipent_account["bank_balance"],
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
