# <img src="assets/icons/box.svg" alt="Inventory icon" width="28" height="28"> Inventory Management System

A comprehensive, feature-rich inventory tracking solution built with Python, Streamlit, and SQLite. This system provides real-time stock level monitoring, automated low stock alerts, barcode scanning integration, and data export capabilities—perfect for small to medium-sized businesses and warehouses.

**Version:** 1.0.0  
**License:** MIT  
**Python:** 3.8+

---

## <img src="assets/icons/star.svg" alt="Features icon" width="22" height="22"> Features

### Core Inventory Management
- **Product Management:** Add, update, search, and delete products with full details
- **Stock Tracking:** Real-time inventory level monitoring with unit pricing
- **Stock Movements:** Complete audit trail of all inventory changes (additions, removals, adjustments)
- **Search & Filter:** Find products by name, barcode, or category instantly

### Inventory Monitoring & Alerts
- **Low Stock Detection:** Automatic alerts when inventory falls below reorder levels
- **Out of Stock Warnings:** Immediate notification when products are depleted
- **Alert Management:** View active alerts and mark them as resolved
- **Reorder Level Configuration:** Set custom reorder thresholds per product

### Barcode Integration
- **Multi-Format Support:** UPC-A, UPC-E, EAN-13, EAN-8, CODE-128, CODE-39
- **Barcode Validation:** Automatic format detection and checksum validation
- **Quick Scanning:** Rapidly update inventory by scanning product barcodes
- **Barcode Lookup:** Find and manage products by barcode instantly

### Data Management & Reporting
- **CSV Export:** Export inventory data to CSV format for external analysis
- **Multiple Reports:** 
  - Complete inventory export
  - Low stock products report
  - Stock movement history
  - Alert reports
- **Inventory Summary:** Dashboard with key metrics and statistics
- **Data Backup:** Easy export of all inventory data

### User Interface
- **Streamlit GUI:** Modern, responsive web-based interface
- **Dashboard:** At-a-glance inventory overview with key metrics
- **Multi-Tab Navigation:** Organized sections for different operations
- **Real-time Updates:** Instant reflection of inventory changes
- **Mobile-Friendly:** Responsive design works on desktops and tablets

---

## <img src="assets/icons/clipboard.svg" alt="Table of contents icon" width="22" height="22"> Table of Contents

- [Installation](#installation)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Usage Guide](#usage-guide)
- [API Reference](#api-reference)
- [Testing](#testing)
- [Configuration](#configuration)
- [Database Schema](#database-schema)
- [Barcode Formats](#barcode-formats)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

---

## <img src="assets/icons/rocket.svg" alt="Installation icon" width="22" height="22"> Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (optional, for cloning the repository)

### Step 1: Clone or Download the Project

```bash
# Using git
git clone https://github.com/yourusername/inventory-management-system.git
cd inventory-management-system

# Or download the ZIP file and extract it
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
# Install required packages
pip install -r requirements.txt

# For development (testing, linting)
pip install -r requirements.txt
pip install pytest pytest-cov black flake8
```

### Step 4: Verify Installation

```bash
# Check Python version
python --version

# Check installed packages
pip list | grep streamlit

# Run tests to verify everything is working
pytest tests/
```

---

## <img src="assets/icons/target.svg" alt="Quick start icon" width="22" height="22"> Quick Start

### 1. Launch the Application

```bash
# Make sure your virtual environment is activated
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### 2. First Steps

#### Adding Your First Product

1. Go to **Manage Inventory** tab
2. Click the **Add Product** tab
3. Enter product details:
   - **Barcode:** `123456789012` (must be unique)
   - **Name:** `Laptop Computer`
   - **Quantity:** `10`
   - **Reorder Level:** `5`
   - **Price:** `999.99`
4. Click **Add Product**

#### Using Barcode Scanner

1. Go to **Barcode Scanner** tab
2. Scan or enter a product barcode: `123456789012`
3. Select action:
   - **Add Stock:** Add units received
   - **Remove Stock:** Record sales/usage
   - **Set Quantity:** Manually set the quantity
4. Enter quantity and reason
5. Click **Confirm**

#### Viewing Dashboard

1. Click the **Dashboard** tab to see:
   - Total products and items in inventory
   - Total inventory value
   - Number of low stock/out of stock items
   - Active alerts
   - Top products by value

#### Exporting Data

1. Go to **Reports** tab
2. Choose export type:
   - **Export All Products:** CSV with all inventory
   - **Low Stock Report:** Only low stock items
   - **Summary Report:** Statistical overview
3. Click the export button and download the CSV file

---

## <img src="assets/icons/folder.svg" alt="Project structure icon" width="22" height="22"> Project Structure

```
inventory-management-system/
├── app.py                          # Main Streamlit application
├── requirements.txt                # Python dependencies
├── pytest.ini                      # Pytest configuration
├── pyproject.toml                  # Project metadata
├── README.md                       # This file
├── .gitignore                      # Git ignore rules
│
├── src/                            # Source code
│   ├── __init__.py                # Package initialization
│   ├── database.py                # Database operations (SQLite)
│   ├── inventory.py               # Inventory business logic
│   ├── barcode.py                 # Barcode scanning & validation
│   └── csv_exporter.py            # CSV export functionality
│
├── tests/                          # Test suite
│   ├── __init__.py
│   ├── test_database.py           # Database tests
│   ├── test_inventory.py          # Inventory manager tests
│   ├── test_barcode.py            # Barcode scanner tests
│   └── test_csv_exporter.py       # CSV exporter tests
│
└── data/                           # Data directory
    ├── inventory.db               # SQLite database (created on first run)
    └── export_*.csv               # Exported CSV files
```

---

## <img src="assets/icons/book.svg" alt="Usage guide icon" width="22" height="22"> Usage Guide

### Dashboard

The Dashboard provides an at-a-glance overview of your inventory:

- **Total Products:** Number of unique products in inventory
- **Total Items:** Sum of all items across all products
- **Inventory Value:** Total monetary value of all stock
- **Low Stock Count:** Number of products below reorder level
- **Out of Stock:** Number of products with zero quantity

**Recent Alerts Section** shows the 5 most recent low stock warnings.
**Top Products Section** displays your 5 most valuable products.

### Managing Inventory

#### View Products Tab
- **Search:** Filter products by name, barcode, or category
- **Table View:** See all product details in a sortable table
- Quickly identify high-value items and stock levels

#### Add Product Tab
- Enter complete product information
- Set custom reorder levels based on business needs
- Supports product categorization
- Validates input for data quality

#### Edit Product Tab
- Select a product from dropdown
- Modify quantity, price, or reorder level
- Delete products (with associated records removed)
- Real-time form validation

### Barcode Scanner

#### Quick Scan Mode
- **Enter Barcode:** Manually type or scan barcode
- **Format Detection:** Automatically identifies barcode format
- **Validation:** Checks barcode validity and checksum
- **Product Lookup:** Displays product if found
- **Quick Update:** Add, remove, or set stock quantities
- **Reason Tracking:** Record reason for stock change

#### Validation Tool
- Test barcode formats before adding products
- View detailed format detection results
- Validate checksums for standard formats

### Stock Movements

View complete history of all stock changes:
- **Movement Type:** IN (received), OUT (sold), ADJUSTMENT (manual)
- **Quantity:** Amount changed
- **Reason:** Business reason for change
- **Timestamp:** When the change occurred
- **Export Option:** Download movement history as CSV

### Alerts Management

Real-time alert system for inventory issues:

- **Alert Types:**
  - <img src="assets/icons/alert-circle.svg" alt="Out of stock icon" width="18" height="18"> **OUT_OF_STOCK:** Product quantity is 0
  - <img src="assets/icons/alert-triangle.svg" alt="Low stock icon" width="18" height="18"> **LOW_STOCK:** Product below reorder level

- **Alert Features:**
  - Shows product name and current stock
  - Displays alert creation time
  - One-click resolution
  - Automatically resolves when stock rises above reorder level

- **Alert Lifecycle:**
  1. Alert created when product falls below threshold
  2. Visible in Alerts tab and Dashboard
  3. Mark as resolved manually or automatically when stock is replenished

### Reports & Exports

#### Export All Products
- Complete inventory snapshot
- Includes all product details and calculated values
- CSV format for Excel/spreadsheet compatibility

#### Low Stock Report
- Only products below reorder level
- Shows stock deficit (how much more is needed)
- Useful for purchasing/procurement

#### Summary Report
- Statistical overview of entire inventory
- Key metrics and calculations
- High-level inventory health assessment

#### Data Contained in Exports
- Product ID and barcode
- Name, description, category
- Current quantity and reorder level
- Unit price and total value
- Creation and update timestamps
- Stock movement references

### Settings

- **Database Info:** View database location and size
- **Data Backup:** Quick export of complete inventory
- **System Info:** Version and feature information

---

## <img src="assets/icons/plug.svg" alt="API reference icon" width="22" height="22"> API Reference

### Database Module (`src/database.py`)

#### Database Class

```python
from src.database import Database

db = Database(db_path="data/inventory.db")
```

**Methods:**

- `add_product(barcode, name, quantity, reorder_level, unit_price, description, category)` → int
  - Adds a new product; returns product ID
  - Raises `ValueError` if barcode already exists

- `get_product(product_id)` → Dict | None
  - Retrieves product details by ID

- `get_product_by_barcode(barcode)` → Dict | None
  - Retrieves product details by barcode

- `get_all_products()` → List[Dict]
  - Returns all products sorted by name

- `update_quantity(product_id, new_quantity, movement_type, reason)` → bool
  - Updates quantity and logs movement

- `search_products(query)` → List[Dict]
  - Searches by name, barcode, or category

- `get_low_stock_products()` → List[Dict]
  - Returns products at or below reorder level

- `get_stock_movements(product_id)` → List[Dict]
  - Returns movement history for a product

- `delete_product(product_id)` → bool
  - Deletes product and associated records

### Inventory Manager Module (`src/inventory.py`)

#### InventoryManager Class

```python
from src.inventory import InventoryManager

inventory = InventoryManager(db_path="data/inventory.db")
```

**Methods:**

- `add_product(barcode, name, quantity, reorder_level, unit_price, description, category)` → Dict
  - Adds product with validation
  - Raises `ValueError` for invalid input

- `get_product(product_id)` → Dict | None
  - Gets product details

- `get_all_products()` → List[Dict]
  - Gets all products

- `add_stock(product_id, quantity, reason)` → Dict
  - Adds stock to product; updates alerts

- `remove_stock(product_id, quantity, reason)` → Dict
  - Removes stock; checks availability

- `update_quantity(product_id, quantity, reason)` → Dict
  - Sets exact quantity

- `get_low_stock_products()` → List[Dict]
  - Gets products below reorder level

- `get_active_alerts()` → List[Dict]
  - Gets unresolved alerts

- `resolve_alert(alert_id)` → bool
  - Marks alert as resolved

- `get_inventory_summary()` → Dict
  - Returns summary statistics

### Barcode Scanner Module (`src/barcode.py`)

#### BarcodeScanner Class

```python
from src.barcode import BarcodeScanner

result = BarcodeScanner.scan_barcode("123456789012")
```

**Static Methods:**

- `validate_barcode(barcode)` → bool
  - Validates barcode format

- `detect_format(barcode)` → str | None
  - Detects barcode format

- `scan_barcode(barcode)` → Dict
  - Full scan with validation and format detection

- `checksum_upc_a(barcode)` → bool
  - Validates UPC-A checksum

- `checksum_ean_13(barcode)` → bool
  - Validates EAN-13 checksum

### CSV Exporter Module (`src/csv_exporter.py`)

#### CSVExporter Class

```python
from src.csv_exporter import CSVExporter

path = CSVExporter.export_products(products, "data/export.csv")
```

**Static Methods:**

- `export_products(products, file_path)` → str
  - Exports complete product data

- `export_low_stock(products, file_path)` → str
  - Exports low stock report

- `export_stock_movements(movements, file_path)` → str
  - Exports movement history

- `export_alerts(alerts, file_path)` → str
  - Exports alert report

---

## <img src="assets/icons/test-tube.svg" alt="Testing icon" width="22" height="22"> Testing

The project includes comprehensive pytest test suite with 50+ test cases.

### Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_database.py

# Run specific test class
pytest tests/test_inventory.py::TestInventoryManager

# Run with coverage report
pytest --cov=src tests/
```

### Test Coverage

- **Database Module:** 15+ tests covering all CRUD operations
- **Inventory Manager:** 25+ tests for business logic
- **Barcode Scanner:** 15+ tests for validation and detection
- **CSV Exporter:** 10+ tests for export functionality

### Test Files

- `tests/test_database.py` - Database operations
- `tests/test_inventory.py` - Inventory management
- `tests/test_barcode.py` - Barcode processing
- `tests/test_csv_exporter.py` - CSV export functionality

### Example Test

```python
def test_add_product(inventory):
    """Test adding a product."""
    product = inventory.add_product(
        barcode="123456789012",
        name="Test Product",
        quantity=10,
        reorder_level=5,
        unit_price=29.99
    )
    
    assert product['name'] == "Test Product"
    assert product['quantity'] == 10
```

---

## ⚙️ Configuration

### Streamlit Configuration

Create `.streamlit/config.toml` to customize Streamlit settings:

```toml
[theme]
primaryColor = "#1f77b4"
backgroundColor = "#ffffff"
secondaryBackgroundColor = "#f0f2f6"
textColor = "#262730"
font = "sans serif"

[server]
maxUploadSize = 200
port = 8501
headless = true
```

### Database Configuration

Default SQLite database location: `data/inventory.db`

To use a different location, modify in `app.py`:

```python
inventory = InventoryManager(db_path="custom/path/inventory.db")
```

### Environment Variables

Set environment variables for production deployment:

```bash
# Windows
set STREAMLIT_SERVER_PORT=8501
set DATABASE_PATH=data/inventory.db

# macOS/Linux
export STREAMLIT_SERVER_PORT=8501
export DATABASE_PATH=data/inventory.db
```

---

## <img src="assets/icons/chart.svg" alt="Database schema icon" width="22" height="22"> Database Schema

### Products Table

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER PRIMARY KEY | Unique product identifier |
| barcode | TEXT UNIQUE | Product barcode (must be unique) |
| name | TEXT | Product name |
| description | TEXT | Product description |
| quantity | INTEGER | Current stock quantity |
| reorder_level | INTEGER | Low stock threshold |
| unit_price | REAL | Price per unit |
| category | TEXT | Product category |
| created_at | TIMESTAMP | Creation timestamp |
| updated_at | TIMESTAMP | Last update timestamp |

### Stock Movements Table

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER PRIMARY KEY | Movement identifier |
| product_id | INTEGER FK | Reference to product |
| movement_type | TEXT | Type (IN/OUT/ADJUSTMENT) |
| quantity | INTEGER | Amount changed |
| reason | TEXT | Reason for movement |
| reference_id | TEXT | External reference |
| timestamp | TIMESTAMP | Movement timestamp |

### Alerts Table

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER PRIMARY KEY | Alert identifier |
| product_id | INTEGER FK | Reference to product |
| alert_type | TEXT | Type (LOW_STOCK/OUT_OF_STOCK) |
| message | TEXT | Alert message |
| is_resolved | INTEGER | 0=active, 1=resolved |
| created_at | TIMESTAMP | Creation time |
| resolved_at | TIMESTAMP | Resolution time |

---

## <img src="assets/icons/barcode.svg" alt="Barcode formats icon" width="22" height="22"> Barcode Formats

### Supported Formats

1. **UPC-A** - 12 digits
   - Example: `012000000058`
   - Standard US product code
   - Includes checksum validation

2. **UPC-E** - 8 digits
   - Example: `01200065`
   - Compact UPC format

3. **EAN-13** - 13 digits
   - Example: `5901234123457`
   - International product code
   - Includes checksum validation

4. **EAN-8** - 8 digits
   - Example: `96385074`
   - Compact EAN format

5. **CODE-128** - Alphanumeric
   - Example: `BARCODE123`
   - Variable length

6. **CODE-39** - Limited characters
   - Example: `BARCODE-123`
   - Limited character set

### Barcode Validation

- Automatic format detection
- Checksum validation for UPC-A and EAN-13
- Invalid barcode rejection
- User-friendly error messages

### Using Barcode Scanner with Physical Scanner

1. Set up USB barcode scanner (HID mode)
2. Scanner will input like keyboard
3. Barcode automatically detected and validated
4. Press Enter to process

---

## <img src="assets/icons/wrench.svg" alt="Troubleshooting icon" width="22" height="22"> Troubleshooting

### Common Issues

#### 1. Streamlit Not Found

**Problem:** `ModuleNotFoundError: No module named 'streamlit'`

**Solution:**
```bash
pip install streamlit
# or
pip install -r requirements.txt
```

#### 2. Database Lock Error

**Problem:** `sqlite3.OperationalError: database is locked`

**Solution:**
- Close all other connections to database
- Restart the Streamlit app
- Check if another instance is running

#### 3. Port Already in Use

**Problem:** `Address already in use`

**Solution:**
```bash
# Run on different port
streamlit run app.py --server.port 8502
```

#### 4. Barcode Not Scanning

**Problem:** Barcode scanner not working in Streamlit

**Solution:**
- Ensure scanner is in HID (keyboard emulation) mode
- Test scanner on notepad first
- Check USB connection
- Try manual entry as alternative

#### 5. CSV Export Issues

**Problem:** CSV file not created or corrupted

**Solution:**
```bash
# Check data directory exists
mkdir -p data

# Verify file permissions
ls -la data/
```

#### 6. ImportError on Modules

**Problem:** `ImportError: cannot import name 'InventoryManager'`

**Solution:**
- Verify Python path includes project root
- Run from project directory
- Check `__init__.py` files exist in `src/` and `tests/`

### Debug Mode

Enable debug logging:

```bash
# Windows
set PYTHONVERBOSE=2
streamlit run app.py --logger.level=debug

# macOS/Linux
export PYTHONVERBOSE=2
streamlit run app.py --logger.level=debug
```

### Getting Help

1. Check the README and API Reference
2. Review test files for usage examples
3. Check Streamlit documentation: https://docs.streamlit.io
4. Open an issue on GitHub with error details

---

## <img src="assets/icons/handshake.svg" alt="Contributing icon" width="22" height="22"> Contributing

Contributions are welcome! Here's how to contribute:

### Steps

1. **Fork the repository**
   ```bash
   git clone https://github.com/yourusername/inventory-management-system.git
   cd inventory-management-system
   ```

2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

3. **Make your changes**
   - Follow PEP 8 style guide
   - Add tests for new functionality
   - Update documentation

4. **Run tests**
   ```bash
   pytest tests/ -v
   ```

5. **Commit and push**
   ```bash
   git add .
   git commit -m "Add your feature description"
   git push origin feature/your-feature-name
   ```

6. **Create a pull request**
   - Describe your changes
   - Reference any related issues

### Code Style

- Follow PEP 8
- Use type hints where possible
- Add docstrings to functions and classes
- Maximum line length: 100 characters

### Testing Requirements

- All new features must have tests
- Maintain or improve code coverage
- Run `pytest` before submitting PR

---

## <img src="assets/icons/map.svg" alt="Future enhancements icon" width="22" height="22"> Future Enhancements

Planned features for future releases:

- [ ] REST API (FastAPI/Flask)
- [ ] User authentication and role-based access
- [ ] Advanced reporting with charts/graphs
- [ ] Email notifications for alerts
- [ ] Mobile app
- [ ] Multi-warehouse support
- [ ] Supplier management
- [ ] Order automation
- [ ] Integration with e-commerce platforms
- [ ] Advanced analytics and forecasting

---

## <img src="assets/icons/file.svg" alt="License icon" width="22" height="22"> License

This project is licensed under the MIT License - see the LICENSE file for details.

```
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

---

## <img src="assets/icons/phone.svg" alt="Support icon" width="22" height="22"> Support

For support, questions, or feedback:

- <img src="assets/icons/mail.svg" alt="Email icon" width="18" height="18"> Email: support@inventorymanagement.com
- <img src="assets/icons/bug.svg" alt="Bug report icon" width="18" height="18"> Bug Reports: [GitHub Issues](https://github.com/yourusername/inventory-management-system/issues)
- <img src="assets/icons/chat.svg" alt="Discussions icon" width="18" height="18"> Discussions: [GitHub Discussions](https://github.com/yourusername/inventory-management-system/discussions)

---

## <img src="assets/icons/star.svg" alt="Acknowledgments icon" width="22" height="22"> Acknowledgments

- Built with [Streamlit](https://streamlit.io) - Amazing web app framework for Python
- Database: [SQLite](https://www.sqlite.org) - Reliable, embeddable SQL engine
- Testing: [Pytest](https://pytest.org) - Flexible testing framework
- Community for feedback and suggestions

---

**Last Updated:** November 23, 2024  
**Maintainer:** Inventory Management Team

---

## Quick Reference

### Start the app
```bash
streamlit run app.py
```

### Run tests
```bash
pytest tests/ -v
```

### Generate coverage report
```bash
pytest --cov=src tests/
```

### Export inventory data
Use the Reports tab in the Streamlit app to export CSV files

### Add product via Python
```python
from src.inventory import InventoryManager
inventory = InventoryManager()
product = inventory.add_product(
    barcode="123456789012",
    name="Sample Product",
    quantity=100,
    reorder_level=20,
    unit_price=29.99
)
```

---

For more information, visit the [project repository](https://github.com/yourusername/inventory-management-system) or check the inline code documentation.
