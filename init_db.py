import sqlite3
import os

# Create database and tables directly
db_path = 'db.sqlite3'

# Connect to SQLite database
conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create categories table
cursor.execute('''
CREATE TABLE IF NOT EXISTS forum_category (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name VARCHAR(100) NOT NULL,
    description TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
)
''')

# Insert sample categories
categories = [
    ('General Health', 'General health discussions and questions'),
    ('Mental Health', 'Mental health support and discussions'),
    ('Fitness & Exercise', 'Fitness tips, workout routines, and exercise advice'),
    ('Nutrition', 'Nutrition advice, meal planning, and dietary discussions'),
    ('Sleep Health', 'Sleep disorders, sleep hygiene, and rest-related topics')
]

for name, desc in categories:
    cursor.execute('INSERT OR IGNORE INTO forum_category (name, description) VALUES (?, ?)', (name, desc))

# Create auth_user table
cursor.execute('''
CREATE TABLE IF NOT EXISTS auth_user (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username VARCHAR(150) UNIQUE NOT NULL,
    email VARCHAR(254),
    first_name VARCHAR(150),
    last_name VARCHAR(150),
    password VARCHAR(128),
    is_staff BOOLEAN DEFAULT 0,
    is_active BOOLEAN DEFAULT 1,
    is_superuser BOOLEAN DEFAULT 0,
    date_joined DATETIME DEFAULT CURRENT_TIMESTAMP,
    last_login DATETIME
)
''')

# Insert test user
cursor.execute('''
INSERT OR IGNORE INTO auth_user (username, email, first_name, last_name, password, is_active)
VALUES (?, ?, ?, ?, ?, ?)
''', ('testuser', 'test@test.com', 'Test', 'User', 'pbkdf2_sha256$600000$test$hash', 1))

conn.commit()
conn.close()

print("Database initialized with sample data!")
print("Categories created: 5")
print("Test user created: testuser")
