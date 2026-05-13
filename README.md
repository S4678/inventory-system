# Inventory Management System

A command-line inventory management system built with Python.

## Project Structure

```
inventory-system/
│
├── main.py                     # Application entry point
├── data/
│   ├── products.json           # Persisted product records
│   └── orders.json             # Persisted order records
│
├── models/
│   ├── product.py              # Product dataclass/model
│   └── order.py                # Order & OrderItem dataclasses
│
├── services/
│   ├── inventory_service.py    # Inventory CRUD business logic
│   └── order_service.py        # Order management business logic
│
├── utils/
│   ├── file_handler.py         # JSON file read/write utilities
│   └── helpers.py              # General-purpose helpers
│
├── README.md
└── requirements.txt
```

## Getting Started

### Prerequisites
- Python 3.8+

### Installation

```bash
# Clone / navigate to the project directory
cd inventory-system

# (Optional) Create a virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt
```

### Run

```bash
python main.py
```

## Features

- Add, update, delete, and list products
- Manage stock quantities
- Create and track orders
- Persistent JSON-based storage
