from models import engine, Inventory, User
from sqlmodel import SQLModel, Session, select

# Create all tables
SQLModel.metadata.create_all(engine)

# Insert sample inventory data
sample_data = [
    ("Basketball", "Balls", 45, 29.99, "SportsCo"),
    ("Soccer Ball", "Balls", 60, 24.99, "KickGear"),
    ("Tennis Racket", "Rackets", 30, 89.99, "RacketPro"),
    ("Yoga Mat", "Fitness", 100, 19.99, "FitSupply"),
    ("Running Shoes", "Footwear", 75, 109.99, "StrideTech"),
    ("Baseball Glove", "Accessories", 40, 49.99, "SportsCo"),
    ("Dumbbells 10lb", "Weights", 50, 34.99, "IronWorks"),
    ("Swimming Goggles", "Aquatics", 80, 14.99, "AquaGear"),
    ("Hockey Stick", "Sticks", 25, 69.99, "IceForce"),
    ("Jump Rope", "Fitness", 90, 9.99, "FitSupply"),
]

with Session(engine) as session:
    for item in sample_data:
        inventory_item = Inventory(
            product_name=item[0],
            category=item[1],
            quantity=item[2],
            price=item[3],
            supplier=item[4]
        )
        session.add(inventory_item)
    session.commit()

# Verify the data
with Session(engine) as session:
    statement = select(Inventory)
    results = session.exec(statement)
    rows = results.all()

print(f"{'ID':<5} {'Product':<20} {'Category':<15} {'Qty':<6} {'Price':<10} {'Supplier'}")
print("-" * 70)
for row in rows:
    print(f"{row.id:<5} {row.product_name:<20} {row.category:<15} {row.quantity:<6} ${row.price:<9.2f} {row.supplier}")

print("Database tables created and sample data inserted successfully.")
