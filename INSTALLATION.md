# <img src="assets/icons/wrench.svg" alt="Setup icon" width="28" height="28"> Setup & Installation Guide

## <img src="assets/icons/target.svg" alt="Current status icon" width="22" height="22"> Current Status

- <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> **Virtual environment created:** `.venv/`
- <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> **Streamlit installed:** Version 1.50.0
- <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> **Pytest installed:** For testing
- <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> **Application ready to run**

---

## <img src="assets/icons/rocket.svg" alt="Rocket icon" width="22" height="22"> How to Run the Application

### Option 1: Using Run Script (Easiest)

**Windows:**
```bash
run.bat
```

**macOS/Linux:**
```bash
bash run.sh
```

### Option 2: Manual Startup

**Windows PowerShell:**
```powershell
.\.venv\Scripts\streamlit.exe run app.py
```

**macOS/Linux:**
```bash
.venv/bin/streamlit run app.py
```

---

## <img src="assets/icons/clipboard.svg" alt="Checklist icon" width="22" height="22"> Quick Setup Checklist

- <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> Python 3.14.0 installed
- <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> Virtual environment created (`.venv/`)
- <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> Streamlit 1.50.0 installed
- <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> Pytest installed
- <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> Project files ready

---

## <img src="assets/icons/monitor.svg" alt="First use icon" width="22" height="22"> First Time Using the App

1. **Run the application:**
   ```bash
   run.bat  # Windows
   bash run.sh  # macOS/Linux
   ```

2. **Open in browser:**
   - App will open at `http://localhost:8501`
   - If not, manually open that URL

3. **Create your first product:**
   - Click "Manage Inventory" in sidebar
   - Click "Add Product" tab
   - Fill in details:
     - Barcode: `123456789012`
     - Name: `Sample Item`
     - Quantity: `10`
     - Price: `29.99`
   - Click "Add Product"

4. **Try barcode scanning:**
   - Go to "Barcode Scanner"
   - Enter barcode: `123456789012`
   - Test quick updates

---

## <img src="assets/icons/test-tube.svg" alt="Running tests icon" width="22" height="22"> Running Tests

```bash
# Activate virtual environment first (Windows)
.\.venv\Scripts\activate

# Or on macOS/Linux
source .venv/bin/activate

# Run all tests
pytest tests/ -v

# Run specific test file
pytest tests/test_inventory.py -v

# Run with coverage
pytest --cov=src tests/
```

---

## <img src="assets/icons/box.svg" alt="Packages icon" width="22" height="22"> Installing Additional Packages

If you need to install more packages:

```bash
# Windows
.\.venv\Scripts\pip.exe install package-name

# macOS/Linux
.venv/bin/pip install package-name
```

---

## <img src="assets/icons/wrench.svg" alt="Troubleshooting icon" width="22" height="22"> Troubleshooting

### Issue: "Streamlit not found"

**Solution:**
```bash
# Windows
.\.venv\Scripts\python.exe -m pip install streamlit

# macOS/Linux
.venv/bin/python -m pip install streamlit
```

### Issue: Port 8501 already in use

**Solution:**
```bash
# Windows
.\.venv\Scripts\streamlit.exe run app.py --server.port 8502

# macOS/Linux
.venv/bin/streamlit run app.py --server.port 8502
```

### Issue: "ModuleNotFoundError: No module named 'src'"

**Solution:**
Make sure you're running from the project root directory:
```bash
cd c:\Users\EBELE NZE\Desktop\Project- Group 7
run.bat
```

### Issue: Tests not found

**Solution:**
```bash
# Make sure you're in the project root
pytest tests/ -v

# Or with full path
pytest "c:\Users\EBELE NZE\Desktop\Project- Group 7\tests" -v
```

---

## <img src="assets/icons/book.svg" alt="Documentation icon" width="22" height="22"> Documentation

- **README.md** - Complete documentation
- **QUICKSTART.md** - Quick start guide
- **START_HERE.md** - First steps
- **API_REFERENCE** - See README for detailed API docs

---

## <img src="assets/icons/lightbulb.svg" alt="Pro tips icon" width="22" height="22"> Pro Tips

1. **Keep the virtual environment activated** when working on the project
2. **Use relative imports** in your code (already done in this project)
3. **Test frequently** with `pytest` before running the app
4. **Check database** at `data/inventory.db` to see stored data

---

## <img src="assets/icons/refresh.svg" alt="Environment management icon" width="22" height="22"> Virtual Environment Management

### Activate Virtual Environment

**Windows:**
```bash
.\.venv\Scripts\activate
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

### Deactivate Virtual Environment

```bash
deactivate
```

### Reinstall All Dependencies

```bash
# Remove and recreate
rmdir .venv /s /q  # Windows
rm -rf .venv  # macOS/Linux

# Recreate
python -m venv .venv

# Reinstall
# Windows
.\.venv\Scripts\pip.exe install streamlit pandas pytest

# macOS/Linux
.venv/bin/pip install streamlit pandas pytest
```

---

## <img src="assets/icons/book.svg" alt="Next steps icon" width="22" height="22"> Next Steps

1. <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> Run the application
2. <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> Add some test products
3. <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> Try the barcode scanner
4. <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> Export data to CSV
5. <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> Run the test suite
6. <img src="assets/icons/check.svg" alt="Check icon" width="16" height="16"> Read the full README.md

---

## <img src="assets/icons/info.svg" alt="Help icon" width="22" height="22"> Getting Help

1. **Check START_HERE.md** for quick reference
2. **Check README.md** for complete guide
3. **Look at tests/** for code examples
4. **Check CONTRIBUTING.md** for development info

---

## <img src="assets/icons/star.svg" alt="All set icon" width="22" height="22"> You're All Set!

Everything is configured and ready to go. Simply run:

```bash
run.bat  # Windows
bash run.sh  # macOS/Linux
```

Then open `http://localhost:8501` in your browser.

**Enjoy using the Inventory Management System!**
