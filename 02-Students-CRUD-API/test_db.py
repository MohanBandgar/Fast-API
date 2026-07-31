import db

print("Testing direct database connection...")
try:
    db.create_table()
    print("Success! The database script works fine on its own.")
except Exception as e:
    print(f"Error caught: {e}")