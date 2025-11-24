# Quick Start Guide

## <img src="assets/icons/rocket.svg" alt="Rocket icon" width="22" height="22"> Get Up and Running in 5 Minutes

### Step 1: Install Python Packages (1 minute)

```bash
pip install -r requirements.txt
```

### Step 2: Initialize the System (30 seconds)

```bash
python setup.py
```

This will:
- ✓ Check Python version
- ✓ Create necessary directories
- ✓ Initialize the SQLite database
- ✓ Verify all dependencies

### Step 3: Launch the Application (30 seconds)

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## <img src="assets/icons/book.svg" alt="Book icon" width="22" height="22"> First Actions

### Add Your First Product

1. Click **Manage Inventory** in sidebar
2. Click **Add Product** tab
3. Fill in the form:
   - Barcode: `123456789012`
   - Name: `Sample Laptop`
   - Quantity: `5`
   - Reorder Level: `3`
   - Unit Price: `999.99`
4. Click **Add Product**

### Scan a Barcode

1. Click **Barcode Scanner** in sidebar
2. Enter barcode: `123456789012`
3. Click **Add Stock** option
4. Enter quantity: `5`
5. Click **Confirm**

### View Dashboard

1. Click **Dashboard** in sidebar
2. See your inventory metrics
3. Check for any alerts

### Export Data

1. Click **Reports** in sidebar
2. Select report type
3. Click export button
4. Download CSV file

---

## <img src="assets/icons/test-tube.svg" alt="Testing icon" width="22" height="22"> Run Tests

```bash
# Run all tests
pytest

# Run with details
pytest -v

# Generate coverage report
pytest --cov=src tests/
```

---

## <img src="assets/icons/folder.svg" alt="Project files icon" width="22" height="22"> Project Files

Key files created:

```
✓ app.py                 - Main Streamlit application
✓ src/database.py        - SQLite operations
✓ src/inventory.py       - Business logic
✓ src/barcode.py         - Barcode scanning
✓ src/csv_exporter.py    - CSV export
✓ tests/                 - Comprehensive test suite
✓ requirements.txt       - Python dependencies
✓ README.md              - Full documentation
✓ CONTRIBUTING.md        - Contribution guide
✓ pytest.ini             - Test configuration
```

---

## <img src="assets/icons/target.svg" alt="Common commands icon" width="22" height="22"> Common Commands

```bash
# Start app
streamlit run app.py

# Run tests
pytest tests/ -v

# Check code style
black src/ tests/ app.py

# Generate coverage
pytest --cov=src tests/

# Setup system
python setup.py
```

---

## <img src="assets/icons/info.svg" alt="Help icon" width="22" height="22"> Need Help?

- <img src="assets/icons/book.svg" alt="Documentation icon" width="18" height="18"> Read the full [README.md](README.md)
- <img src="assets/icons/test-tube.svg" alt="Testing icon" width="18" height="18"> Check [tests/](tests/) for usage examples
- <img src="assets/icons/handshake.svg" alt="Contribution icon" width="18" height="18"> See [CONTRIBUTING.md](CONTRIBUTING.md) for development guide

---

## <img src="assets/icons/chart.svg" alt="Features icon" width="22" height="22"> Features at a Glance

✅ Real-time inventory tracking  
✅ Automatic low-stock alerts  
✅ Barcode scanning (UPC/EAN/CODE formats)  
✅ Stock movement history  
✅ CSV export reports  
✅ Streamlit GUI  
✅ SQLite database  
✅ 50+ pytest tests  

---

Enjoy using the Inventory Management System!
