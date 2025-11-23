
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Add CORS middleware to allow requests from the Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

class User(BaseModel):
    name: str
    pin_number: str
    nic_number: str
    debit_card_number: str
    bank_balance: float = 0.0

class Transfer(BaseModel):
    sender_name: str
    recipient_name: str
    amount: float

# In-memory "database"
db = {
    "Ali": User(name="Ali", pin_number="1234", nic_number="12345-6789012-3", debit_card_number="1234-5678-9012-3456", bank_balance=1000.0),
    "Ahmed": User(name="Ahmed", pin_number="5678", nic_number="54321-0987654-3", debit_card_number="6543-2109-8765-4321", bank_balance=500.0),
}

class Login(BaseModel):
    name: str
    pin_number: str

@app.post("/authenticate")
def authenticate(login: Login):
    if login.name in db and db[login.name].pin_number == login.pin_number:
        return {"message": "Authentication successful", "user": db[login.name]}
    raise HTTPException(status_code=401, detail="Invalid credentials")

@app.post("/register")
def register(user: User):
    if user.name in db:
        raise HTTPException(status_code=400, detail="Username already exists")
    db[user.name] = user
    return {"message": "User created successfully", "user": user}


@app.post("/bank-transfer")
def bank_transfer(transfer: Transfer):
    if transfer.sender_name not in db:
        raise HTTPException(status_code=404, detail="Sender not found")
    if transfer.recipient_name not in db:
        raise HTTPException(status_code=404, detail="Recipient not found")
    
    sender = db[transfer.sender_name]
    recipient = db[transfer.recipient_name]

    if sender.bank_balance < transfer.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    sender.bank_balance -= transfer.amount
    recipient.bank_balance += transfer.amount

    return {"message": "Transfer successful", "sender": sender, "recipient": recipient}

@app.get("/users/{name}")
def get_user(name: str):
    if name in db:
        return db[name]
    raise HTTPException(status_code=404, detail="User not found")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
