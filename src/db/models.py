from sqlmodel import SQLModel, Relationship
import uuid
from datetime import datetime
from sqlmodel import Field, Column
import sqlalchemy.dialects.postgresql as pg
from sqlalchemy import UniqueConstraint
from typing import Optional, List
from enums import Status


class User(SQLModel, table=True):
    __tablename__ = "users"
    id: uuid.UUID = Field(
        sa_column=Column(
            pg.UUID(as_uuid=True), nullable=False, primary_key=True, default=uuid.uuid4
        )
    )
    email: str = Field(nullable=False, unique=True)
    username: str = Field(nullable=False, unique=True)
    hashed_password: str
    role: str
    is_active: bool = Field(default=True)
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    updated_at: datetime = Field(
        sa_column=Column(pg.TIMESTAMP, default=datetime.now, onupdate=datetime.now)
    )

    cart: Optional["Cart"] = Relationship(
        back_populates="user", sa_relationship_kwargs={"uselist": False}
    )

    orders:List["Order"] =  Relationship(back_populates="user")


class Cart(SQLModel, table=True):
    __tablename__ = "carts"
    id: uuid.UUID = Field(
        sa_column=Column(
            pg.UUID(as_uuid=True), primary_key=True, nullable=False, default=uuid.uuid4
        )
    )

    user_id: uuid.UUID = Field(
        unique=True,
        foreign_key="users.id",
        nullable=False,
        sa_column=Column(pg.UUID(as_uuid=True)),
    )

    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    updated_at: datetime = Field(
        sa_column=Column(pg.TIMESTAMP, default=datetime.now, onupdate=datetime.now)
    )

    user: Optional["User"] = Relationship(back_populates="cart")
    cart_items: List["CartItems"] = Relationship(back_populates="cart")


class CartItems(SQLModel, table=True):
    __tablename__ = "cart_items"

    id: uuid.UUID = Field(primary_key=True, nullable=False, default_factory=uuid.uuid4)
    cart_id: uuid.UUID = Field(foreign_key="carts.id")
    product_id: uuid.UUID = Field(foreign_key="products.id")
    quantity: int
    added_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    product: Optional["Product"] = Relationship(back_populates="cart_items")
    cart: Optional["Cart"] = Relationship(back_populates="cart_items")

    __table_args__ = (
        UniqueConstraint("cart_id", "product_id", name="uq_cart_product"),
    )


class Category(SQLModel, table=True):
    __tablename__ = "categories"
    id: uuid.UUID = Field(primary_key=True, default_factory=uuid.uuid4, nullable=False)
    name: str
    description: str
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    products: List["Product"] = Relationship(back_populates="category")


class Product(SQLModel, table=True):
    __tablename__ = "products"
    id: uuid.UUID = Field(primary_key=True, nullable=False, default_factory=uuid.uuid4)
    name: str
    description: str
    price: int
    stock_quantity: int
    category_id: uuid.UUID = Field(foreign_key="categories.id")
    is_active: bool = Field(default=True)
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    updated_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    category: Optional["Category"] = Relationship(back_populates="products")
    cart_items: List["CartItems"] = Relationship(back_populates="product")
    order_items: List["OrderItems"] = Relationship(back_populates="product")


class Order(SQLModel, table=True):
    __tablename__="orders"
    id: uuid.UUID = Field(sa_column=Column(pg.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4))
    user_id: uuid.UUID = Field(foreign_key="users.id")
    total_amount: int
    status: Status = Field(default=Status.pending)
    created_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    updated_at: datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now))
    user: Optional["User"] = Relationship(back_populates="orders")
    order_items: List["OrderItems"] = Relationship(back_populates="order")

class OrderItems(SQLModel, table=True):
    __tablename__="order_items"
    id: uuid.UUID = Field(sa_column=Column(pg.UUID(as_uuid=True), primary_key=True, default=uuid.uuid4))
    order_id: uuid.UUID = Field(foreign_key="orders.id")
    product_id: uuid.UUID = Field(foreign_key="products.id")
    quantity: int
    price_at_purchase: int
    order: Optional["Order"] = Relationship(back_populates="order_items")
    product: Optional["Product"] = Relationship(back_populates="order_items")

