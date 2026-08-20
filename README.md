# Le Chateau Restaurant Web App

A Flask-based restaurant web application for browsing a menu, managing a shopping cart, placing orders, submitting reviews, and viewing sales through an admin dashboard.

## Features

- Restaurant menu with category filters
- Shopping cart and checkout flow
- Customer login and registration UI
- Customer order dashboard
- Customer reviews
- Database-backed sales records
- Admin login
- Admin sales dashboard
- Product category creation from the admin dashboard

## Technology

- Python 3.13+
- Flask 2.3.3
- Flask-SQLAlchemy
- Flask-Login
- Flask-Bcrypt
- SQLite by default
- HTML, CSS, and vanilla JavaScript

## Project Structure

```text
web app/
├── app/
│   ├── __init__.py          # Flask application factory and extensions
│   ├── config.py            # Environment-based configuration
│   ├── model.py             # Database models
│   ├── routes.py            # Customer routes and sales API
│   ├── admin/               # Admin blueprint and admin logic
│   ├── templates/           # Jinja templates
│   │   └── admin/           # Admin login and dashboard templates
│   └── static/              # CSS and JavaScript assets
├── instance/                # Local application data
├── requirements.txt         # Python dependencies
├── run.py                   # Development server entry point
├── .env                    # Local environment values; do not commit
└── README.md
```

## Setup on Windows

Open PowerShell in the project folder:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell blocks activation, run the project interpreter directly:

```powershell
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the project root:

```env
SECRET_KEY=replace-with-a-long-random-secret
DATABASE_URL=sqlite:///hotel.db
ADMIN_USERNAME=admin
ADMIN_EMAIL=admin@example.com
ADMIN_PASSWORD=replace-with-a-strong-password
```

Do not commit `.env` to source control. Use a strong password outside local development.

## Run the Application

```powershell
.\venv\Scripts\python.exe run.py
```

Open the application at:

```text
http://127.0.0.1:5000/
```

The application creates missing database tables automatically when it starts.

## Main Routes

| Route | Method | Purpose |
|---|---:|---|
| `/` | GET | Customer-facing restaurant homepage |
| `/rooms` | GET | List available rooms |
| `/room/<room_id>` | GET | View room details |
| `/dashboard` | GET | Customer booking dashboard |
| `/api/sales` | POST | Store a completed customer sale |
| `/admin/login` | GET, POST | Admin login |
| `/admin/` | GET | Admin sales and category dashboard |
| `/admin/categories` | POST | Add a product category |
| `/admin/logout` | GET | End the admin session |

## Admin Access

Use the values configured by `ADMIN_USERNAME`, `ADMIN_EMAIL`, and `ADMIN_PASSWORD` in `.env`.

The admin dashboard provides:

- Total sales amount
- Number of completed orders
- Number of product categories
- Recent sales table
- New product category creation

Only the configured admin username or email can access the admin dashboard.

## Database Models

The application currently contains models for:

- `User` - customer accounts
- `Room` - room information
- `Booking` - room bookings
- `Review` - customer reviews
- `ProductCategory` - restaurant menu categories
- `Sale` - completed customer orders

## Development Notes

- The default database is SQLite.
- Customer order data is sent to `/api/sales` before the order is shown as completed in the browser.
- Admin routes should remain separate from customer routes under the `/admin` URL prefix.
- Replace the development secret and admin password before deployment.
- Set `debug=False` when running in production.

## License

This project is intended for private or client-specific development. Add the appropriate license before public distribution.
