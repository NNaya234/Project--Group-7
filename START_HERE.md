# <img src="assets/icons/rocket.svg" alt="Rocket icon" width="28" height="28"> START HERE - Quick Reference

## <img src="assets/icons/bolt.svg" alt="Fast start icon" width="22" height="22"> Fastest Way to Get Started

### Windows
```bash
run.bat
```

### macOS/Linux
```bash
bash run.sh
```

### Manual Start
```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## <img src="assets/icons/box.svg" alt="Inventory icon" width="22" height="22"> What You Have

✅ **Complete Inventory Management System**
- Real-time stock tracking
- Barcode scanning (6 formats)
- Low-stock alerts
- CSV data export
- Streamlit GUI
- SQLite database
- 50+ pytest tests
- Extensive documentation

---

## <img src="assets/icons/folder.svg" alt="Key files icon" width="22" height="22"> Key Files

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit application |
| `src/database.py` | Database operations |
| `src/inventory.py` | Business logic |
| `src/barcode.py` | Barcode scanning |
| `src/csv_exporter.py` | CSV export |
| `README.md` | Full documentation (READ THIS!) |
| `requirements.txt` | Python dependencies |
| `pytest.ini` | Test configuration |

---

## <img src="assets/icons/target.svg" alt="First steps icon" width="22" height="22"> First 5 Steps

1. **Install packages**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run setup (optional)**
   ```bash
   python setup.py
   ```

3. **Start the app**
   ```bash
   streamlit run app.py
   ```

4. **Open browser**
   - URL: http://localhost:8501

5. **Add first product**
   - Manage Inventory → Add Product
   - Fill in details and click Add

---

## <img src="assets/icons/lightbulb.svg" alt="Common commands icon" width="22" height="22"> Common Commands

```bash
# Start application
streamlit run app.py

# Run tests
pytest tests/ -v

# Run tests with coverage
pytest --cov=src tests/

# Generate coverage report
pytest --cov=src --cov-report=html tests/

# Format code
black src/ tests/ app.py

# Check code style
flake8 src/ tests/ app.py

# Run setup
python setup.py
```

---

## <img src="assets/icons/book.svg" alt="Documentation icon" width="22" height="22"> Documentation

- **README.md** - Complete guide (2500+ lines)
- **QUICKSTART.md** - 5-minute setup
- **CONTRIBUTING.md** - Development guide
- **CHANGELOG.md** - Version history
- **PROJECT_SUMMARY.md** - What was built

---

## <img src="assets/icons/monitor.svg" alt="GUI pages icon" width="22" height="22"> GUI Pages

1. **Dashboard** - Overview with metrics
2. **Manage Inventory** - Add/edit products
3. **Barcode Scanner** - Quick updates
4. **Stock Movements** - History
5. **Alerts** - Warnings
6. **Reports** - Export data
7. **Settings** - Database info

---

## <img src="assets/icons/test-tube.svg" alt="Testing icon" width="22" height="22"> Testing

```bash
# All tests
pytest

# Specific file
pytest tests/test_inventory.py

# Specific test
pytest tests/test_inventory.py::TestInventoryManager::test_add_product

# With coverage
pytest --cov=src tests/
```

**Total Tests:** 50+

---

## <img src="assets/icons/clipboard.svg" alt="Project structure icon" width="22" height="22"> Project Structure

```
Project/
├── app.py                    ← Main application
├── src/                      ← Source code
│   ├── database.py          ← Database layer
│   ├── inventory.py         ← Business logic
│   ├── barcode.py           ← Barcode handling
│   └── csv_exporter.py      ← CSV export
├── tests/                   ← Test suite (50+ tests)
│   ├── test_database.py
│   ├── test_inventory.py
│   ├── test_barcode.py
│   └── test_csv_exporter.py
├── data/                    ← Database stored here
├── README.md                ← Full documentation
└── requirements.txt         ← Dependencies
```

---

## ✨ Features

✅ Real-time inventory tracking  
✅ Automatic low-stock alerts  
✅ Barcode scanning (UPC/EAN/CODE)  
✅ Stock movement history  
✅ CSV export reports  
✅ Streamlit GUI  
✅ SQLite database  
✅ 50+ comprehensive tests  
✅ Production-ready code  
✅ Extensive documentation  

---

## <img src="assets/icons/wrench.svg" alt="System requirements icon" width="22" height="22"> System Requirements

- Python 3.8+
- 50MB disk space
- 256MB RAM (minimum)
- Windows/macOS/Linux

---

## <img src="assets/icons/phone.svg" alt="Support icon" width="22" height="22"> Need Help?

1. **Quick Answer:** Check QUICKSTART.md
2. **Detailed Help:** Read README.md
3. **Code Examples:** Look at tests/
4. **Development:** See CONTRIBUTING.md
5. **Problem:** Check README troubleshooting section

---

## <img src="assets/icons/graduation.svg" alt="Learning path icon" width="22" height="22"> Learning Path

1. Read this file (you are here!)
2. Run the application: `streamlit run app.py`
3. Try the features in the GUI
4. Read README.md for detailed guide
5. Look at src/ files for code structure
6. Check tests/ for usage examples
7. Review CONTRIBUTING.md for development

---

## ✅ Verification

Check that everything works:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run tests
pytest tests/ -v

# 3. Start app
streamlit run app.py

# 4. Open http://localhost:8501
# 5. Add a product and verify it works
```

---

## <img src="assets/icons/chart.svg" alt="Quick stats icon" width="22" height="22"> Quick Stats

- **Production Code:** 2,000+ lines
- **Test Code:** 900+ lines
- **Documentation:** 5,000+ lines
- **Test Cases:** 50+
- **Features:** 20+
- **Code Coverage:** 80%+

---

## <img src="assets/icons/rocket.svg" alt="Ready icon" width="22" height="22"> Ready to Go!

Everything is set up and ready to use. Start with:

**Windows:** `run.bat`  
**Mac/Linux:** `bash run.sh`  
**Manual:** `streamlit run app.py`

Then open http://localhost:8501

---

## <img src="assets/icons/chat.svg" alt="Pro tips icon" width="22" height="22"> Pro Tips

1. Use Barcode Scanner for fast inventory updates
2. Set up meaningful reorder levels for alerts
3. Export reports regularly for backup
4. Check Dashboard for inventory health
5. Use search feature to find products quickly

---

**Happy Inventory Managing!**

*For complete documentation, see README.md*
