import sqlite3

# Connect to the database
conn = sqlite3.connect("milma_booth.db")
cursor = conn.cursor()

# Check if the admin user already exists
cursor.execute(
    "SELECT COUNT(*) FROM users WHERE username = ?",
    ("admin",)
)

count = cursor.fetchone()[0]

if count == 0:
    cursor.execute("""
        INSERT INTO users
        (username, password, full_name, role)
        VALUES (?, ?, ?, ?)
    """, (
        "admin",
        "admin123",
        "Administrator",
        "Admin"
    ))

    conn.commit()
    print("✅ Administrator account created successfully.")

else:
    print("ℹ️ Administrator account already exists.")

conn.close()