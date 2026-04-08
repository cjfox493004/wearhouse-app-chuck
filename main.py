from fastapi.staticfiles import StaticFiles
from fastapi import FastAPI, HTTPException
from sqlmodel import Session, select
from models import engine, Inventory, User, UserCreate
import bcrypt

app = FastAPI()

def hash_password(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(password.encode(), hashed.encode())

@app.get("/inventory")
def get_inventory():
    with Session(engine) as session:
        statement = select(Inventory)
        records = session.exec(statement).all()
        return records

@app.delete('/inventory/{id}')
def delete_item(id:int):
    with Session(engine) as session:
        statement = select(Inventory).where(Inventory.id == id)
        record = session.exec(statement).one()
        session.delete(record)
        session.commit()

@app.post("/inventory")
def create_inventory(item: Inventory):
    with Session(engine) as session:
        session.add(item)
        session.commit()
        session.refresh(item)
        return item

@app.put("/inventory/{id}")
def update_inventory(id: int, item: Inventory):
    with Session(engine) as session:
        statement = select(Inventory).where(Inventory.id == id)
        record = session.exec(statement).one()
        record.product_name = item.product_name
        record.category = item.category
        record.quantity = item.quantity
        record.price = item.price
        record.supplier = item.supplier
        session.commit()
        return record

@app.post("/register")
def register(user: UserCreate):
    with Session(engine) as session:
        # Check if username already exists
        existing_user = session.exec(select(User).where(User.username == user.username)).first()
        if existing_user:
            raise HTTPException(status_code=400, detail="Username already exists")
        
        # Hash the password
        hashed_password = hash_password(user.password)
        
        # Create new user
        new_user = User(username=user.username, password_hash=hashed_password)
        session.add(new_user)
        session.commit()
        session.refresh(new_user)
        
        return {"message": "User registered successfully", "user_id": new_user.id}

app.mount("/", StaticFiles(directory="static", html=True), name="static")