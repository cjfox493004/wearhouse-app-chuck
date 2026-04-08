from sqlmodel import SQLModel, Field, create_engine
from pydantic import BaseModel

engine = create_engine("sqlite:///inventory.db")


class Inventory(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    product_name: str
    category: str
    quantity: int
    price: float
    supplier: str | None = None


class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(unique=True)
    password_hash: str


class UserCreate(BaseModel):
    username: str
    password: str
