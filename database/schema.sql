-- Users
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL
);

-- Categories
CREATE TABLE categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    category_name TEXT NOT NULL
);

-- Products
CREATE TABLE products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product_code TEXT UNIQUE,
    product_name TEXT NOT NULL,
    malayalam_name TEXT,
    category_id INTEGER,
    purchase_price REAL,
    selling_price REAL,
    opening_stock REAL DEFAULT 0,
    current_stock REAL DEFAULT 0,
    reorder_level REAL DEFAULT 0,
    FOREIGN KEY(category_id) REFERENCES categories(id)
);

-- Customers
CREATE TABLE customers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    phone TEXT,
    address TEXT,
    balance REAL DEFAULT 0
);

-- Suppliers
CREATE TABLE suppliers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    supplier_name TEXT,
    phone TEXT,
    address TEXT,
    balance REAL DEFAULT 0
);

-- Expenses
CREATE TABLE expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    expense_date TEXT,
    description TEXT,
    amount REAL
);-- Settings
CREATE TABLE settings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    booth_name TEXT,
    agency_code TEXT,
    address TEXT,
    phone TEXT,
    gst_number TEXT,
    language TEXT,
    receipt_type TEXT
);
