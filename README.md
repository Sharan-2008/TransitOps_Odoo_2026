# TransitOps 🚚

**Smart Transport Operations Platform built for Odoo Hackathon 2026**

A comprehensive web-based management system designed to streamline transport operations, fleet management, driver coordination, and financial tracking. TransitOps provides businesses with real-time analytics, maintenance scheduling, and operational insights.

---

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Module Overview](#module-overview)
- [Contributing](#contributing)
- [License](#license)

---

## ✨ Features

- **User Authentication**: Secure login system with RBAC for authorized access
- **Dashboard**: Real-time overview of operations and key metrics
- **Vehicle Management**: Track and manage fleet vehicles
- **Driver Management**: Manage driver information and performance
- **Trip Management**: Monitor and schedule trips with detailed tracking
- **Maintenance Tracking**: Schedule and log vehicle maintenance
- **Finance Management**: Track expenses, revenue, and financial performance
- **Analytics**: Comprehensive analytics and reporting tools
- **Responsive Design**: Clean, intuitive web interface built with Streamlit

---

## 🛠️ Tech Stack

- **Frontend**: [Streamlit](https://streamlit.io/) - Python-based web framework
- **Backend**: Python 3.x
- **Database**: MySQL
- **Authentication**: Custom authentication service
- **Environment Management**: Python-dotenv

---

## 📁 Project Structure

```
TransitOps/
├── app.py                      # Main application entry point
├── requirements.txt            # Project dependencies
├── README.md                   # This file
├── database/
│   ├── __init__.py
│   └── db.py                   # Database initialization and operations
├── pages/
│   ├── analytics.py            # Analytics dashboard
│   ├── dashboard.py            # Main dashboard
│   ├── drivers.py              # Driver management
│   ├── finance.py              # Financial tracking
│   ├── maintenance.py          # Maintenance scheduling
│   ├── trips.py                # Trip management
│   └── vehicles.py             # Vehicle management
├── services/
│   ├── __init__.py
│   ├── analytics_services.py   # Analytics business logic
│   ├── auth_services.py        # Authentication logic
│   ├── driver_services.py      # Driver operations
│   ├── finance_services.py     # Finance operations
│   ├── maintenance_services.py # Maintenance operations
│   ├── trip_services.py        # Trip operations
│   └── vehicle_services.py     # Vehicle operations
└── utils/
    └── __init__.py             # Utility functions
```

---

## 💻 Installation

### Prerequisites

- Python 3.7 or higher
- MySQL Server 5.7 or higher
- pip (Python package manager)

### Steps

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd "TransitOps -Odoo 2026"
   ```

2. **Create Virtual Environment** (Optional but recommended)
   ```bash
   python -m venv venv
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure Environment Variables**
   Create a `.env` file in the root directory:
   ```env
   DB_HOST=localhost
   DB_USER=your_mysql_user
   DB_PASSWORD=your_mysql_password
   DB_NAME=transitops_db
   ```

5. **Initialize Database**
   The database tables will be created automatically on first run.

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the project root with the following variables:

```env
# MySQL Database Configuration
DB_HOST=localhost          # MySQL server host
DB_USER=root               # MySQL username
DB_PASSWORD=your_password  # MySQL password
DB_NAME=transitops_db      # Database name

# Optional Configuration
DEBUG=False                # Enable debug mode
```

### Database Setup

The application will automatically:
1. Create the MySQL database if it doesn't exist
2. Generate all required tables on startup
3. Ensure proper schema structure

---

## 🚀 Usage

### Running the Application

```bash
streamlit run app.py
```

The application will be available at `http://localhost:8501`

### First Time Setup

1. Application starts and creates necessary database tables
2. Navigate to login page
3. Enter your credentials to access the dashboard
4. Use the sidebar menu to navigate between modules

### Access Modules

- **Dashboard**: Overview and key metrics
- **Vehicles**: Add, view, and manage fleet vehicles
- **Drivers**: Manage driver profiles and assignments
- **Trips**: Create and track transportation trips
- **Maintenance**: Schedule and track maintenance activities
- **Finance**: Monitor expenses and revenue
- **Analytics**: View detailed reports and insights

---

## 📦 Module Overview

### Database Module (`database/`)
Handles all database operations including:
- Connection management
- Table creation and schema management
- Data persistence

### Pages Module (`pages/`)
Streamlit pages providing user interfaces for:
- Dashboard display
- Vehicle management
- Driver management
- Trip scheduling
- Maintenance tracking
- Financial management
- Analytics visualization

### Services Module (`services/`)
Business logic layer containing:
- Authentication and authorization
- Data operations and queries
- Business rule implementations
- Service-specific validations

### Utils Module (`utils/`)
Shared utilities and helper functions

---

## 📋 Requirements

See `requirements.txt` for complete dependency list:
- streamlit
- mysql-connector-python
- python-dotenv

---

## 📝 License

This project was developed for Odoo Hackathon 2026.

---

## 📞 Support

For issues or questions regarding TransitOps, please create an issue in the repository or contact the development team.



