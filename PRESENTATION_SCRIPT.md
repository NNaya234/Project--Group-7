# 10-Minute Presentation Script – Inventory Management System

> Approx. 10 minutes – ~1200–1500 words. Use this as a guide, not a word‑for‑word speech.

---

## 1. Opening (0:00 – 1:00)

**Slide / Screen:** Project title, tech stack, your name(s).

**Script:**

Today I’ll be presenting our **Inventory Management System**, a complete stock‑tracking solution built with **Python**, a **Streamlit** web interface, and an **SQLite** database.

It’s designed for **small to medium businesses and warehouses** that need real‑time visibility into their inventory: what they have, where it is, what’s running low, and what needs to be reordered.

I’ll walk through three things:
- The **problem** we’re solving
- The **features and user experience**
- The **architecture and key implementation details** under the hood

---

## 2. Problem & Goals (1:00 – 2:00)

**Script:**

Many small businesses still manage inventory with **spreadsheets** or even **paper**. That leads to:
- Stockouts because no one sees low stock in time
- Over‑ordering because there’s no global view of quantities
- No **audit trail** of stock movements – you can’t answer “who changed what and why?”

Our goal was to build a tool that is:
- **Simple to use** – run a web UI with one command
- **Accurate and auditable** – every stock change is logged
- **Actionable** – automatic **low‑stock and out‑of‑stock alerts**
- **Extensible** – clean separation of UI, business logic, and data layer

---

## 3. High-Level Feature Overview (2:00 – 3:30)

**Slide / Demo sections:** Feature bullets from `README.md` / `PROJECT_SUMMARY.md`.

**Script:**

At a high level, our system provides:

- **Core inventory management**
  - Add, edit, search, and delete products
  - Track quantities, prices, and categories
- **Stock monitoring & alerts**
  - Automatic **LOW_STOCK** and **OUT_OF_STOCK** alerts
  - Alerts visible on the dashboard and in a dedicated Alerts page
- **Barcode integration**
  - Supports multiple formats (UPC‑A, EAN‑13, etc.)
  - Validates format and checksum so bad barcodes are caught early
- **Reporting & CSV export**
  - Export all products, low‑stock lists, stock movement history, and alerts
- **Streamlit user interface**
  - A web‑based dashboard with multiple tabs: Dashboard, Manage Inventory, Barcode Scanner, Stock Movements, Alerts, Reports, and Settings

This combination gives a small business nearly everything they need to track stock reliably.

---

## 4. Demo Flow – User Experience (3:30 – 6:00)

Use this section while **showing the Streamlit app** (`streamlit run app.py`).

### 4.1 Dashboard

**Script:**

When the user opens the app, they land on the **Dashboard**.

Here we summarize the current state of the inventory using **stat cards**:
- **Total Products** – how many unique SKUs we track
- **Total Items** – sum of quantities across all products
- **Inventory Value** – total monetary value (quantity × unit price)
- **Low Stock** and **Out of Stock** counts

The dashboard is backed by the `InventoryManager.get_inventory_summary()` method, which queries all products, computes total quantities and value, and counts low‑stock and out‑of‑stock items.

This gives stakeholders a **quick health check** without digging into tables.

### 4.2 Manage Inventory

**Script:**

Next, in the **Manage Inventory** section, users can:
- **View products** in a searchable table
- **Add new products** with barcode, name, quantity, reorder level, price, and category
- **Edit or delete** existing products

When a product is added, we don’t just store a row. The `InventoryManager.add_product()` method:
- Validates input (no negative quantities, required fields, etc.)
- Creates the product in the database
- Logs an initial stock movement
- Immediately checks if the starting quantity is **below the reorder level** and, if so, creates a **LOW_STOCK alert**.

So from the very first insert, the system maintains both state and audit trail.

### 4.3 Barcode Scanner

**Script:**

Our **Barcode Scanner** tab is built around the `BarcodeScanner` class (`src/barcode.py`).

When the user scans or types a barcode:
- We **detect the format** using regex patterns for UPC‑A, UPC‑E, EAN‑13, EAN‑8, CODE‑128, and CODE‑39.
- We **validate the barcode**; for UPC‑A and EAN‑13 we also check the **checksum** to verify integrity.

If the barcode is valid and matches a product, the user can:
- **Add stock** (e.g., receiving shipment)
- **Remove stock** (e.g., sales or usage)
- **Set quantity** directly

Each of these operations is routed to `InventoryManager.add_stock()`, `remove_stock()`, or `update_quantity()`, which always log a movement and re‑evaluate alerts.

### 4.4 Stock Movements, Alerts, and Reports

**Script:**

The **Stock Movements** page exposes the **full audit trail**. Every time stock changes, `Database.update_quantity()` inserts a row into the `stock_movements` table with:
- Product ID
- Movement type (`IN`, `OUT`, or `ADJUSTMENT`)
- Quantity change
- Reason and timestamp

The **Alerts** page shows active **LOW_STOCK** and **OUT_OF_STOCK** alerts. Alerts are created in `Database.create_alert()` and resolved either:
- Automatically when stock rises above the reorder level, or
- Manually by the user via `InventoryManager.resolve_alert()`.

Finally, the **Reports** page uses `CSVExporter` (`src/csv_exporter.py`) to export:
- All products
- Low‑stock products
- Stock movements
- Alerts

Exports are written as timestamped CSV files in the `data/` directory, ready for use in Excel or other tools.

---

## 5. Architecture & Code Structure (6:00 – 8:30)

Switch here to a **diagram or code view**: show the `src/` folder and high‑level relationships.

**Script:**

Architecturally, we organized the project into **three main layers**:

1. **Presentation layer – `app.py`**
   - Built with **Streamlit**
   - Handles layout, navigation, and event handling
   - Calls into the `InventoryManager`, `BarcodeScanner`, and `CSVExporter` classes

2. **Business logic layer – `InventoryManager` (`src/inventory.py`)**
   - Implements all **domain rules**: how stock can change, when alerts are raised or resolved, how summaries are computed
   - Acts as a **facade** over the database, so the UI never talks to SQLite directly

3. **Data access and utilities – `Database`, `BarcodeScanner`, `CSVExporter`**
   - `Database` (`src/database.py`) encapsulates **all SQL**: table creation, CRUD, stock movements, alerts
   - `BarcodeScanner` (`src/barcode.py`) encapsulates validation and checksum logic
   - `CSVExporter` (`src/csv_exporter.py`) handles writing CSV files with consistent column structures

This separation gives us several benefits:
- The UI can change (for example, to a REST API or React frontend) without touching the core logic.
- Most business rules are concentrated in one place (`InventoryManager`), which simplifies testing.
- The database logic is isolated, making it easier to swap SQLite for another backend in the future.

You can see this clearly in `app.py`, where the Streamlit pages simply:
- Read user input
- Call `InventoryManager` methods
- Render the result

All **complex decisions** (for example, when to raise or resolve an alert) are handled deeper in the stack.

---

## 6. Data Model & Alerts Logic (8:30 – 9:30)

**Script:**

Our SQLite database uses **three main tables**:

- `products` – core product data: barcode, name, quantity, reorder level, price, category, timestamps
- `stock_movements` – audit log: `product_id`, type, quantity change, reason, reference ID, timestamp
- `alerts` – alert records: `product_id`, alert type (`LOW_STOCK`, `OUT_OF_STOCK`), message, resolved flag, timestamps

Whenever quantity changes, `Database.update_quantity()`:
- Reads the current quantity
- Updates the product row
- Inserts a **stock_movement** row capturing the delta and reason

Then `InventoryManager._manage_stock_alerts()` ensures alert state is correct:
- If quantity is **≤ reorder level** and there is no active alert, it creates one
- If quantity moves **above reorder level**, it resolves any existing alerts for that product

This design means alerts are **derived from state** but still **persisted** as historical records.

---

## 7. Testing & Quality (9:30 – 10:00)

**Script:**

Finally, we backed the system with a **comprehensive pytest test suite** in the `tests/` folder:
- `test_database.py` covers database CRUD, stock movements, and alerts
- `test_inventory.py` covers business logic: adding products, stock operations, summaries, and edge cases
- `test_barcode.py` validates format detection and checksums
- `test_csv_exporter.py` verifies CSV outputs

This gives us confidence that changes in one area (for example, changing validation rules) do not silently break others.

To run tests:

```bash
pytest tests/ -v
```

---

## 8. Closing & Takeaways

**Script:**

To summarize:
- We built a **full inventory management solution** with a clean architecture
- It supports **real‑time monitoring, barcode integration, automatic alerts, and reporting**
- The codebase is structured and tested, making it a solid foundation for future extensions like multi‑user support or an external API

I’m happy to take any questions about the design, implementation, or how this could be extended.

---

## 9. Sample Q&A

Use these to prepare for likely questions.

### Q1. Why did you choose SQLite and Streamlit?

**Answer:**
SQLite is lightweight, file‑based, and requires no separate server, which is ideal for small to medium deployments or demos. It still supports transactions and relational integrity. Streamlit lets us build a **data‑focused web UI quickly in pure Python**, without managing HTML/CSS/JS manually. For a single‑user or small‑team internal tool, this combination is fast to develop and easy to deploy.

### Q2. How would this scale to more users or higher load?

**Answer:**
Architecturally, the **business logic is separated** from the UI and database details. That means we could:
- Replace Streamlit with a REST API + separate frontend
- Swap SQLite for PostgreSQL or MySQL
- Add authentication and role‑based access control on top

Because `InventoryManager` exposes a clean interface, most of those changes would be isolated to the presentation and data layers.

### Q3. How do you ensure data consistency when stock changes?

**Answer:**
Every stock update flows through a **single path**: first the `InventoryManager`, which validates the operation, then `Database.update_quantity()`, which:
- Reads the current quantity
- Updates the product atomically in SQLite
- Inserts a **stock movement** record

This ensures the **product quantity** and the **audit trail** are always in sync. We also use database transactions so either both operations succeed or neither does.

### Q4. What happens when stock goes from healthy to low or back to normal?

**Answer:**
After any quantity change, `_manage_stock_alerts()` compares the new quantity to the product’s reorder level:
- If quantity ≤ reorder level and there is no active alert, it inserts a **LOW_STOCK** or **OUT_OF_STOCK** alert.
- If quantity > reorder level and alerts exist, it marks them as resolved.

This creates a **simple state machine**: normal → low stock → resolved, which the UI reflects via the Alerts and Dashboard pages.

### Q5. How robust is the barcode validation?

**Answer:**
We define regex patterns for major barcode formats and, for **UPC‑A** and **EAN‑13**, we compute and verify the **checksum digit**. The `scan_barcode()` method returns a structured dictionary with:
- Raw barcode
- Detected format
- Validity flag
- Checksum validity (where applicable)

The UI can then decide whether to accept or reject the scan, preventing invalid barcodes from entering the system.

### Q6. How would you extend this project next?

**Answer:**
Some natural next steps are:
- User accounts and permissions
- A REST API for integration with POS systems
- Email or SMS notifications when stock crosses thresholds
- More advanced analytics (forecasting, ABC analysis) based on the existing stock movement data.
