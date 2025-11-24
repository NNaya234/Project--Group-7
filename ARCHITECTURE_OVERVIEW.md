# Inventory Management System – Code & Architecture Overview

This document gives a **deep, code‑level overview** of the Inventory Management System: modules, responsibilities, important flows, and how the layers interact.

---

## 1. High-Level Architecture

The project follows a **layered architecture** with clear separation of concerns:

- **Presentation Layer** – `app.py`
  - Streamlit web UI
  - Handles layouts, forms, navigation, and rendering
  - Delegates all business operations to backend classes

- **Domain / Business Logic Layer** – `src/inventory.py`
  - `InventoryManager` class
  - Encapsulates core inventory rules (stock operations, alerts, summaries)
  - Orchestrates calls to the database and utilities

- **Infrastructure & Utilities Layer** – `src/database.py`, `src/barcode.py`, `src/csv_exporter.py`, `src/icons.py`
  - `Database`: SQLite data access and schema
  - `BarcodeScanner`: format detection, normalization, checksum validation
  - `CSVExporter`: structured exports of products, low‑stock, movements, alerts
  - `icons`: small helpers to render SVG icons in the Streamlit UI

Additionally, the `tests/` package provides a **safety net** around each layer.

The core principle is that **`app.py` never talks SQL directly**. Instead, it calls into `InventoryManager` and other helper classes, which hide persistence and validation details.

---

## 2. Data Model & Database Layer (`src/database.py`)

### 2.1 Tables

The `Database` class sets up and manages three main tables in a single SQLite file, defaulting to `data/inventory.db`:

- **`products`**
  - `id` (PK, autoincrement)
  - `barcode` (unique, text)
  - `name` (text)
  - `description` (text, nullable)
  - `quantity` (integer)
  - `reorder_level` (integer)
  - `unit_price` (real)
  - `category` (text, nullable)
  - `created_at`, `updated_at` (timestamps)

- **`stock_movements`**
  - `id` (PK)
  - `product_id` (FK → `products.id`)
  - `movement_type` (IN / OUT / ADJUSTMENT)
  - `quantity` (integer, signed, representing the delta)
  - `reason` (text)
  - `reference_id` (text, e.g., order or document number)
  - `timestamp` (timestamp)

- **`alerts`**
  - `id` (PK)
  - `product_id` (FK → `products.id`)
  - `alert_type` (LOW_STOCK / OUT_OF_STOCK)
  - `message` (text)
  - `is_resolved` (0/1)
  - `created_at`, `resolved_at` (timestamps)

These tables are created in `Database.init_db()`, which is automatically called in the constructor.

### 2.2 Connections and Row Mapping

The `get_connection()` method:
- Creates a new SQLite connection pointing to `self.db_path`
- Sets `row_factory` to `sqlite3.Row`, so rows can be converted to dictionaries easily (`dict(row)`)

This pattern is used by all read and write methods to keep the calling code simple.

### 2.3 Core Methods

Key `Database` methods include:

- `add_product(barcode, name, quantity, reorder_level, unit_price, description, category) -> int`
  - Inserts a new product
  - Logs an initial `stock_movements` entry (type `IN`, reason `Initial stock`)
  - Enforces `barcode` uniqueness via a UNIQUE constraint
  - Raises `ValueError` if the barcode already exists (by catching `sqlite3.IntegrityError`)

- `get_product(product_id) -> Optional[Dict]`
- `get_product_by_barcode(barcode) -> Optional[Dict]`
- `get_all_products() -> List[Dict]`

Each of these executes a simple SELECT and converts the result(s) to dictionaries.

- `update_quantity(product_id, new_quantity, movement_type="ADJUSTMENT", reason="") -> bool`
  - Reads the **current quantity**
  - Calculates the delta (`quantity_change`)
  - Updates the `products.quantity` and `updated_at`
  - Inserts a corresponding row into `stock_movements` with the delta and reason
  - Uses a transaction so both operations succeed together

- `get_low_stock_products() -> List[Dict]`
  - Returns products where `quantity <= reorder_level`

- `get_stock_movements(product_id) -> List[Dict]`
  - Returns movement history for a specific product, newest first

- `create_alert(product_id, alert_type, message) -> int`
- `get_active_alerts() -> List[Dict]`
- `resolve_alert(alert_id) -> bool`

These methods implement the **alert lifecycle** at the persistence level – creation, retrieval of unresolved alerts, and resolution.

Overall, `Database` plays the role of a **repository**: a thin, focused abstraction around SQL statements.

---

## 3. Business Logic Layer (`src/inventory.py`)

### 3.1 `InventoryManager` Responsibilities

`InventoryManager` coordinates all inventory operations and sits between the UI and the raw database.

Key responsibilities:
- Validate domain rules (non‑negative quantities, existence of products, etc.)
- Choose appropriate **movement types** (`IN`, `OUT`, `ADJUSTMENT`)
- Manage **alerts** based on stock levels
- Provide **summary statistics** for dashboards

### 3.2 Important Methods

- `add_product(barcode, name, quantity=0, reorder_level=10, unit_price=0.0, description="", category="") -> Dict`
  - Validates barcode and name
  - Ensures quantity and reorder level are not negative
  - Delegates persistence to `Database.add_product()`
  - If initial `quantity <= reorder_level`, immediately creates a **LOW_STOCK alert** via `Database.create_alert()`
  - Returns the freshly created product record from `Database.get_product()`

- `update_quantity(product_id, quantity, reason="") -> Dict`
  - Guards against negative quantities
  - Verifies that the product exists
  - Computes the movement type:
    - `IN` if new quantity > old
    - `OUT` if new quantity < old
    - `ADJUSTMENT` if unchanged
  - Calls `Database.update_quantity()` with this movement type and reason
  - Calls `_manage_stock_alerts()` to ensure alerts reflect the new level

- `add_stock(product_id, quantity, reason="") -> Dict`
  - For positive increments only
  - Computes new quantity as `current + quantity`
  - Reuses `update_quantity()` for consistent behavior

- `remove_stock(product_id, quantity, reason="") -> Dict`
  - Validates that the quantity to remove is positive and does not exceed available stock
  - Computes new quantity as `current - quantity`
  - Delegates to `update_quantity()`

- `get_low_stock_products()`, `get_stock_movements(product_id)`, `get_active_alerts()`, `resolve_alert(alert_id)`, `delete_product(product_id)`
  - Mostly thin proxies around `Database` methods with additional checks and error messages

- `get_inventory_summary() -> Dict`
  - Fetches all products and low‑stock products
  - Computes:
    - `total_products`
    - `total_items` (sum of quantities)
    - `total_value` (sum of `quantity * unit_price`)
    - `low_stock_count`
    - `out_of_stock_count` (products with quantity == 0)

### 3.3 Alert Management Logic

The private method `_manage_stock_alerts(product_id, quantity, reorder_level)` implements the alert state machine:

1. Retrieves the product and all active alerts for that product
2. If `quantity <= reorder_level`:
   - If there is **no active alert**, create a new one
   - The type is `OUT_OF_STOCK` if `quantity == 0`, otherwise `LOW_STOCK`
3. If `quantity > reorder_level`:
   - Resolve **all active alerts** for that product via `Database.resolve_alert()`

This keeps alert logic centralized and ensures every quantity change leads to a consistent alert state.

---

## 4. Barcode Utilities (`src/barcode.py`)

The `BarcodeScanner` class provides **format detection** and **validation** for common barcode standards.

### 4.1 Supported Formats

The `BARCODE_FORMATS` dictionary maps format names to regex patterns:
- `UPC_A`: exactly 12 digits
- `UPC_E`: 8 digits
- `EAN_13`: 13 digits
- `EAN_8`: 8 digits
- `CODE_128`: alphanumeric with some punctuation
- `CODE_39`: uppercase alphanumeric with limited extra characters

### 4.2 Core Methods

- `validate_barcode(barcode: str) -> bool`
  - Strips whitespace and checks that the barcode string matches **any** of the patterns

- `detect_format(barcode: str) -> Optional[str>`
  - Returns the first format name whose regex matches the input

- `checksum_upc_a(barcode: str) -> bool`
  - Implements the standard UPC‑A checksum algorithm:
    - Sum of digits in odd positions × 3 + sum of digits in even positions
    - Check digit is `(10 - (sum % 10)) % 10`

- `checksum_ean_13(barcode: str) -> bool`
  - Implements EAN‑13 checksum:
    - Sum of digits in odd positions + 3 × sum of digits in even positions
    - Check digit is computed similarly

- `scan_barcode(barcode: str) -> Dict`
  - Normalizes input and returns a rich dictionary:
    - `raw_barcode`
    - `is_valid`
    - `format`
    - `clean_barcode`
    - `checksum_valid` (for UPC‑A and EAN‑13)

- `normalize_barcode(barcode: str) -> str`
  - Trims whitespace
  - Strips common numeric prefixes and suffix spaces

These methods allow the UI to make informed decisions: accept, reject, or warn on suspicious barcodes.

---

## 5. CSV Export (`src/csv_exporter.py`)

The `CSVExporter` class centralizes all logic for writing CSV files into the `data/` directory.

Each method follows the same pattern:
- If `file_path` is not given, generate one with a timestamp (`YYYYMMDD_HHMMSS`)
- Ensure parent directories exist
- Validate that the input list is non‑empty; otherwise raise `ValueError`
- Define a stable `fieldnames` list
- Use `csv.DictWriter` to write a header and rows

### 5.1 Methods

- `export_products(products: List[Dict], file_path: str = None) -> str`
  - Columns include ID, Barcode, Name, Description, Quantity, Reorder Level, Unit Price, Category, Total Value, Created At, Updated At
  - Formats monetary values as `$xx.yy`

- `export_low_stock(products: List[Dict], file_path: str = None) -> str`
  - Columns include Current Stock, Reorder Level, and a computed `Stock Deficit`

- `export_stock_movements(movements: List[Dict], file_path: str = None) -> str`
  - Columns include movement type, quantity, reason, reference ID, timestamp

- `export_alerts(alerts: List[Dict], file_path: str = None) -> str`
  - Columns include alert type, message, status (Active/Resolved), and timestamps

By centralizing exports, any change in format or additional columns can be made in one place.

---

## 6. Presentation Layer (`app.py`)

`app.py` is the **entry point** and builds the user interface using Streamlit.

### 6.1 Initialization & Session State

- Configures the page via `st.set_page_config()` (title, icon, layout)
- Initializes `st.session_state.inventory` as an `InventoryManager` instance
- Uses a `refresh_counter` in session state to force UI updates when needed

Helper functions:
- `refresh_page()` increments the refresh counter
- `get_inventory()` returns the `InventoryManager` from session state
- `render_heading(level, icon, text)` renders a heading with a custom SVG icon
- `build_stat_card(...)` generates HTML for dashboard stat cards
- `status_badge(text, tone)` renders inline status labels

Custom CSS is injected via `st.markdown(..., unsafe_allow_html=True)` to give the app a **polished, modern look**.

### 6.2 Navigation & Pages

`main()` defines the global layout:
- Renders the main heading
- Uses a sidebar `radio` control for navigation between pages:
  - `Dashboard`
  - `Manage Inventory`
  - `Barcode Scanner`
  - `Stock Movements`
  - `Alerts`
  - `Reports`
  - `Settings`

For each choice, `main()` calls the corresponding `show_*` function (e.g. `show_dashboard`, `show_manage_inventory`, etc.). Each of these:
- Uses Streamlit widgets (forms, inputs, buttons)
- Calls methods on `InventoryManager`, `BarcodeScanner`, or `CSVExporter`
- Displays feedback to the user (tables, success/error messages, alerts)

The key design decision here is that **no business rules live in the UI**. The UI simply:
1. Collects user input
2. Calls the appropriate backend method
3. Displays the returned data or error message

---

## 7. Testing Strategy (`tests/`)

The `tests/` directory mirrors the structure of `src/` and validates each component:

- `test_database.py`
  - Verifies that tables are created correctly
  - Tests CRUD operations, update_quantity behavior, stock movement logging, and alerts

- `test_inventory.py`
  - Tests adding products, stock increases/decreases, summary statistics, and alert behavior
  - Verifies that invalid operations (like negative quantities or removing too much stock) raise the correct exceptions

- `test_barcode.py`
  - Ensures format detection and checksum logic are correct

- `test_csv_exporter.py`
  - Checks that CSV files are created with expected columns and content

Running tests with `pytest` provides regression protection when refactoring the code or adding features.

```bash
pytest tests/ -v
```

---

## 8. Extensibility & Future Work

Because of the layered design, several extensions are straightforward:

- **Swap UI**
  - Replace Streamlit with a FastAPI/Flask REST API and a separate frontend
  - Keep `InventoryManager`, `Database`, `BarcodeScanner`, and `CSVExporter` intact

- **Swap Database**
  - Implement a new repository class targeting PostgreSQL/MySQL
  - Inject it into `InventoryManager` instead of `Database`

- **Add Authentication & Roles**
  - Introduce a user model and permissions in the UI layer
  - Restrict certain operations (like deletion) based on role

- **Advanced Analytics**
  - Build new modules that analyze `stock_movements` for trends, forecasting, and ABC classification

The current architecture intentionally isolates concerns so each of these improvements can be made with **minimal ripple effects** across the codebase.

---

## 9. How to Read the Codebase

If you’re new to the project, a good reading order is:

1. `PROJECT_SUMMARY.md` and `README.md` – understand features and behavior
2. `app.py` – see how the user interacts with the system
3. `src/inventory.py` – learn the business rules and main flows
4. `src/database.py` – study the persistence model and schema
5. `src/barcode.py` and `src/csv_exporter.py` – supporting utilities
6. `tests/` – see concrete examples of how each part is used

From there, you can confidently extend or refactor the system while relying on the test suite to catch regressions.
