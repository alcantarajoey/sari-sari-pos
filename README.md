# Sari-Sari Store POS — Python Flask

A point-of-sale system for a sari-sari store built with Python Flask.
Data is saved to `data.json` so everything persists between restarts.

## File structure

```
sari_sari_pos/
├── app.py              ← Flask server + REST API
├── data.json           ← Auto-created on first run (persistent storage)
├── requirements.txt
├── README.md
└── templates/
    └── index.html      ← Full POS interface (served by Flask)
```

## Setup & run

```bash
# 1. Install Flask (only needed once)
pip install flask

# 2. Start the server
python app.py

# 3. Open in your browser
#    http://localhost:5000
```

## REST API endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | /api/categories | List all categories |
| POST | /api/categories | Add category |
| PUT | /api/categories/<id> | Update category |
| DELETE | /api/categories/<id> | Delete category (cascades products) |
| GET | /api/products | List all products |
| POST | /api/products | Add product |
| PUT | /api/products/<id> | Update product |
| DELETE | /api/products/<id> | Delete product |
| POST | /api/checkout | Process payment, deduct stock |
| GET | /api/sales | Sales summary + per-product stats |

## Features
- POS screen with category filter and product search
- Add to cart, adjust quantity, quick cash buttons
- Receipt modal after payment
- Product & category management (add / edit / delete)
- Low-stock and out-of-stock badges
- Sales dashboard (transactions, revenue, profit)
- Export to Excel (.xlsx) or CSV
- All data saved to data.json automatically
