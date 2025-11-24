"""Streamlit GUI for Inventory Management System."""

from __future__ import annotations

import html
import os
from datetime import datetime
from pathlib import Path

import streamlit as st

from src.barcode import BarcodeScanner
from src.csv_exporter import CSVExporter
from src.icons import get_icon_path, icon_markup
from src.inventory import InventoryManager


# Configure page
st.set_page_config(
    page_title="Inventory Management System",
    page_icon=get_icon_path("box"),
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize session state
if "inventory" not in st.session_state:
    st.session_state.inventory = InventoryManager()

if "refresh_counter" not in st.session_state:
    st.session_state.refresh_counter = 0


def refresh_page():
    """Trigger page refresh."""
    st.session_state.refresh_counter += 1


def get_inventory():
    """Get inventory manager instance."""
    return st.session_state.inventory


def render_heading(level: int, icon: str, text: str) -> None:
    """Render a semantic heading with an accompanying icon."""
    level = max(1, min(level, 3))
    tag = f"h{level}"
    text_html = html.escape(text)
    st.markdown(
        (
            f'<{tag} class="section-heading">'
            f"{icon_markup(icon, decorative=True, size=32)}"
            f"<span>{text_html}</span>"
            f"</{tag}>"
        ),
        unsafe_allow_html=True,
    )


def build_stat_card(
    label: str,
    value: str,
    icon: str,
    *,
    tone: str = "neutral",
    subtitle: str | None = None,
) -> str:
    """Return HTML markup for a dashboard statistic card."""
    label_html = html.escape(label)
    value_html = html.escape(value)
    subtitle_html = html.escape(subtitle) if subtitle else ""
    tone_class = tone if tone in {"neutral", "success", "warning", "danger"} else "neutral"
    icon_html = icon_markup(icon, decorative=True, size=28, classes="stat-card__svg")
    subtitle_block = f'<span class="stat-card__subtext">{subtitle_html}</span>' if subtitle else ""
    return (
        f'<article class="stat-card stat-card--{tone_class}">'
        f'<div class="stat-card__icon">{icon_html}</div>'
        f'<div class="stat-card__body">'
        f'<span class="stat-card__label">{label_html}</span>'
        f'<span class="stat-card__value">{value_html}</span>'
        f"{subtitle_block}"
        f"</div>"
        f"</article>"
    )


def status_badge(text: str, tone: str) -> str:
    """Return HTML for an inline status badge."""
    safe_text = html.escape(text)
    tone_class = tone if tone in {"success", "warning", "danger"} else "success"
    return (
        f'<span class="status-badge status-badge--{tone_class}">'
        f"{icon_markup('check' if tone_class == 'success' else ('alert-triangle' if tone_class == 'warning' else 'alert-circle'), decorative=True, size=14)}"
        f"{safe_text}</span>"
    )


# Custom CSS
st.markdown(
    """
    <style>
    :root {
        --ims-background: #f6f8fb;
        --ims-surface: #ffffff;
        --ims-border: #e2e8f0;
        --ims-text: #0f172a;
        --ims-muted: #64748b;
        --ims-info: #1d4ed8;
        --ims-info-soft: #e8f0ff;
        --ims-success: #047857;
        --ims-success-soft: #e6f6f0;
        --ims-warning: #b45309;
        --ims-warning-soft: #fff3d6;
        --ims-danger: #b91c1c;
        --ims-danger-soft: #fde2e2;
    }

    body {
        background: var(--ims-background);
    }

    h1.section-heading,
    h2.section-heading,
    h3.section-heading {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        color: var(--ims-text);
        margin-bottom: 0.75rem;
    }

    .section-heading .ui-icon {
        width: 32px;
        height: 32px;
        background: var(--ims-info-soft);
        border-radius: 10px;
        color: var(--ims-info);
        padding: 0.35rem;
    }

    .ui-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        line-height: 1;
        color: inherit;
    }

    .ui-icon svg {
        width: 100%;
        height: 100%;
        display: block;
    }

    .stat-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        margin-bottom: 1.5rem;
    }

    .stat-card {
        display: flex;
        gap: 1rem;
        align-items: center;
        background: var(--ims-surface);
        border: 1px solid var(--ims-border);
        border-radius: 14px;
        padding: 1.25rem;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.05);
        min-height: 120px;
    }

    .stat-card__icon {
        width: 52px;
        height: 52px;
        border-radius: 14px;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    .stat-card__body {
        display: flex;
        flex-direction: column;
        flex: 1;
    }

    .stat-card__label {
        font-size: 0.85rem;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        color: var(--ims-muted);
        margin-bottom: 0.35rem;
    }

    .stat-card__value {
        font-size: 1.9rem;
        font-weight: 600;
        color: var(--ims-text);
        line-height: 1.1;
    }

    .stat-card__subtext {
        font-size: 0.85rem;
        color: var(--ims-muted);
        margin-top: 0.35rem;
        display: block;
    }

    .stat-card--neutral .stat-card__icon {
        background: var(--ims-info-soft);
        color: var(--ims-info);
    }

    .stat-card--success .stat-card__icon {
        background: var(--ims-success-soft);
        color: var(--ims-success);
    }

    .stat-card--warning .stat-card__icon {
        background: var(--ims-warning-soft);
        color: var(--ims-warning);
    }

    .stat-card--danger .stat-card__icon {
        background: var(--ims-danger-soft);
        color: var(--ims-danger);
    }

    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        padding: 0.2rem 0.5rem;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }

    .status-badge .ui-icon {
        width: 14px;
        height: 14px;
    }

    .status-badge--success {
        color: var(--ims-success);
        background: var(--ims-success-soft);
    }

    .status-badge--warning {
        color: var(--ims-warning);
        background: var(--ims-warning-soft);
    }

    .status-badge--danger {
        color: var(--ims-danger);
        background: var(--ims-danger-soft);
    }

    .alert-entry {
        display: flex;
        gap: 0.75rem;
        align-items: flex-start;
        border: 1px solid var(--ims-border);
        border-radius: 12px;
        background: var(--ims-surface);
        padding: 0.9rem 1rem;
        margin-bottom: 0.75rem;
    }

    .alert-entry__content {
        flex: 1;
    }

    .alert-entry__content strong {
        color: var(--ims-text);
    }

    .alert-entry__timestamp {
        display: block;
        font-size: 0.75rem;
        color: var(--ims-muted);
        margin-top: 0.3rem;
    }

    .alert-entry--warning {
        border-color: var(--ims-warning-soft);
        background: #fff8ec;
    }

    .alert-entry--danger {
        border-color: var(--ims-danger-soft);
        background: #fff3f3;
    }

    .inline-icon {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 1.1rem;
        height: 1.1rem;
        margin-right: 0.4rem;
    }

    .card-list {
        display: grid;
        gap: 0.75rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def main():
    """Main application."""
    render_heading(1, "box", "Inventory Management System")
    st.divider()

    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.radio(
        "Select Page:",
        [
            "Dashboard",
            "Manage Inventory",
            "Barcode Scanner",
            "Stock Movements",
            "Alerts",
            "Reports",
            "Settings",
        ],
    )

    inventory = get_inventory()

    if page == "Dashboard":
        show_dashboard(inventory)
    elif page == "Manage Inventory":
        show_manage_inventory(inventory)
    elif page == "Barcode Scanner":
        show_barcode_scanner(inventory)
    elif page == "Stock Movements":
        show_stock_movements(inventory)
    elif page == "Alerts":
        show_alerts(inventory)
    elif page == "Reports":
        show_reports(inventory)
    elif page == "Settings":
        show_settings()


def show_dashboard(inventory):
    """Display dashboard with summary statistics."""
    render_heading(2, "chart", "Dashboard")

    # Get summary
    summary = inventory.get_inventory_summary()

    low_stock_count = summary["low_stock_count"]
    out_of_stock_count = summary["out_of_stock_count"]

    cards = [
        build_stat_card(
            "Total Products",
            str(summary["total_products"]),
            "stack",
            subtitle="SKUs being tracked",
        ),
        build_stat_card(
            "Total Items",
            f"{summary['total_items']:,}",
            "layers",
            subtitle="Units on hand",
        ),
        build_stat_card(
            "Inventory Value",
            f"${summary['total_value']:,.2f}",
            "currency",
            subtitle="Current on-hand value",
        ),
        build_stat_card(
            "Low Stock",
            str(low_stock_count),
            "alert-triangle",
            tone="warning" if low_stock_count else "success",
            subtitle="Needs attention" if low_stock_count else "All thresholds satisfied",
        ),
        build_stat_card(
            "Out of Stock",
            str(out_of_stock_count),
            "alert-circle",
            tone="danger" if out_of_stock_count else "success",
            subtitle="Backorder required" if out_of_stock_count else "Available",
        ),
    ]

    stat_markup = "".join(cards)
    st.markdown(f'<div class="stat-grid">{stat_markup}</div>', unsafe_allow_html=True)
    st.divider()

    # Recent alerts
    col1, col2 = st.columns(2)

    with col1:
        render_heading(3, "alert-circle", "Active Alerts")
        alerts = inventory.get_active_alerts()
        if alerts:
            for alert in alerts[:5]:
                tone = "danger" if alert["alert_type"] == "OUT_OF_STOCK" else "warning"
                icon = "alert-circle" if tone == "danger" else "alert-triangle"
                heading = (
                    f"{icon_markup(icon, decorative=True, size=18)}"
                    f" <strong>{html.escape(alert['product_name'])}</strong>"
                )
                message = html.escape(alert["message"])
                badge = status_badge(
                    "Critical" if tone == "danger" else "Warning",
                    "danger" if tone == "danger" else "warning",
                )
                st.markdown(
                    (
                        f'<div class="alert-entry alert-entry--{tone}">'
                        f'<div class="alert-entry__content">{heading}<br>{badge} {message}'
                        f"<span class=\"alert-entry__timestamp\">{html.escape(str(alert['created_at']))}</span>"
                        f"</div></div>"
                    ),
                    unsafe_allow_html=True,
                )
        else:
            st.success("No active alerts.")

    with col2:
        render_heading(3, "stack", "Low Stock Products")
        low_stock = inventory.get_low_stock_products()
        if low_stock:
            for product in low_stock[:5]:
                deficit = product["reorder_level"] - product["quantity"]
                product_name = html.escape(product["name"])
                st.markdown(
                    (
                        '<div class="alert-entry alert-entry--warning">'
                        f"<div class=\"alert-entry__content\">{icon_markup('alert-triangle', decorative=True, size=18)}"
                        f" <strong>{product_name}</strong><br>"
                        f"Stock: {product['quantity']} • Need {deficit} more"
                        "</div></div>"
                    ),
                    unsafe_allow_html=True,
                )
        else:
            st.success("All products meet reorder targets.")

    st.divider()

    # Top products by value
    render_heading(3, "chart", "Top 5 Products by Value")
    products = inventory.get_all_products()
    products_by_value = sorted(
        products, key=lambda x: x["quantity"] * x["unit_price"], reverse=True
    )[:5]

    if products_by_value:
        for idx, product in enumerate(products_by_value, 1):
            value = product["quantity"] * product["unit_price"]
            st.write(
                f"{idx}. **{product['name']}** - ${value:,.2f} "
                f"({product['quantity']} × ${product['unit_price']:.2f})"
            )


def show_manage_inventory(inventory):
    """Display inventory management page."""
    render_heading(2, "folder", "Manage Inventory")

    tab1, tab2, tab3 = st.tabs(["View Products", "Add Product", "Edit Product"])

    with tab1:
        render_heading(3, "stack", "View All Products")

        # Search functionality
        search_query = st.text_input("Search products by name, barcode, or category")

        if search_query:
            products = inventory.search_products(search_query)
        else:
            products = inventory.get_all_products()

        if products:
            # Display as table
            st.dataframe(
                data=[
                    {
                        "ID": p["id"],
                        "Barcode": p["barcode"],
                        "Name": p["name"],
                        "Quantity": p["quantity"],
                        "Reorder Level": p["reorder_level"],
                        "Unit Price": f"${p['unit_price']:.2f}",
                        "Category": p["category"] or "-",
                        "Total Value": f"${p['quantity'] * p['unit_price']:.2f}",
                    }
                    for p in products
                ],
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.info("No products found")

    with tab2:
        render_heading(3, "target", "Add New Product")

        col1, col2 = st.columns(2)

        with col1:
            barcode = st.text_input("Barcode", key="new_barcode")
            name = st.text_input("Product Name", key="new_name")
            category = st.text_input("Category", key="new_category")

        with col2:
            quantity = st.number_input("Initial Quantity", min_value=0, value=0, key="new_qty")
            reorder_level = st.number_input(
                "Reorder Level", min_value=0, value=10, key="new_reorder"
            )
            unit_price = st.number_input(
                "Unit Price ($)", min_value=0.0, value=0.0, format="%.2f", key="new_price"
            )

        description = st.text_area("Description", key="new_desc")

        if st.button("Add Product", type="primary"):
            try:
                if not barcode or not name:
                    st.error("Barcode and name are required")
                else:
                    product = inventory.add_product(
                        barcode=barcode,
                        name=name,
                        quantity=quantity,
                        reorder_level=reorder_level,
                        unit_price=unit_price,
                        description=description,
                        category=category,
                    )
                    st.success(f"Product added successfully (ID: {product['id']}).")
                    refresh_page()
            except ValueError as e:
                st.error(f"Error: {str(e)}")

    with tab3:
        render_heading(3, "wrench", "Edit Product")

        products = inventory.get_all_products()
        if products:
            selected_product = st.selectbox(
                "Select Product",
                options=products,
                format_func=lambda p: f"{p['name']} (ID: {p['id']}, Barcode: {p['barcode']})",
            )

            col1, col2 = st.columns(2)

            with col1:
                new_quantity = st.number_input(
                    "Quantity", min_value=0, value=selected_product["quantity"], key="edit_qty"
                )
                new_reorder = st.number_input(
                    "Reorder Level",
                    min_value=0,
                    value=selected_product["reorder_level"],
                    key="edit_reorder",
                )

            with col2:
                new_price = st.number_input(
                    "Unit Price ($)",
                    min_value=0.0,
                    value=float(selected_product["unit_price"]),
                    format="%.2f",
                    key="edit_price",
                )
                new_category = st.text_input(
                    "Category", value=selected_product["category"] or "", key="edit_category"
                )

            new_description = st.text_area(
                "Description", value=selected_product["description"] or "", key="edit_desc"
            )

            col_update, col_delete = st.columns(2)

            with col_update:
                if st.button("Update Product", type="primary"):
                    try:
                        inventory.update_quantity(
                            selected_product["id"], new_quantity, "Manual adjustment"
                        )
                        st.success("Product updated successfully.")
                        refresh_page()
                    except ValueError as e:
                        st.error(f"Error: {str(e)}")

            with col_delete:
                if st.button("Delete Product", type="secondary"):
                    try:
                        inventory.delete_product(selected_product["id"])
                        st.success("Product deleted successfully.")
                        refresh_page()
                    except ValueError as e:
                        st.error(f"Error: {str(e)}")
        else:
            st.info("No products in inventory yet")


def show_barcode_scanner(inventory):
    """Display barcode scanner page."""
    render_heading(2, "barcode", "Barcode Scanner")
    st.markdown("Scan a barcode or enter it manually to quickly update inventory")

    tab1, tab2 = st.tabs(["Quick Scan", "Validate Barcode"])

    with tab1:
        render_heading(3, "target", "Quick Inventory Update")

        barcode_input = st.text_input("Scan or enter barcode:", key="scan_barcode")

        if barcode_input:
            # Validate barcode
            scan_result = BarcodeScanner.scan_barcode(barcode_input)

            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Format", scan_result["format"] or "Unknown")
            with col2:
                st.metric("Valid", "Yes" if scan_result["is_valid"] else "No")
            with col3:
                if scan_result["checksum_valid"] is not None:
                    st.metric("Checksum", "Pass" if scan_result["checksum_valid"] else "Fail")

            # Look up product
            if scan_result["is_valid"]:
                product = inventory.get_product_by_barcode(barcode_input)

                if product:
                    st.success(f"Product found: **{product['name']}**")

                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"Current Stock: **{product['quantity']}**")
                        st.write(f"Reorder Level: **{product['reorder_level']}**")

                    with col2:
                        st.write(f"Price: **${product['unit_price']:.2f}**")
                        st.write(f"Category: **{product['category'] or 'N/A'}**")

                    st.markdown("---")

                    # Quick update options
                    action = st.radio("Action:", ["Add Stock", "Remove Stock", "Set Quantity"])

                    quantity = st.number_input("Quantity:", min_value=0, value=1)
                    reason = st.text_input("Reason (optional):")

                    if st.button("Confirm", type="primary"):
                        try:
                            if action == "Add Stock":
                                inventory.add_stock(product["id"], quantity, reason)
                                st.success(f"Added {quantity} units.")
                            elif action == "Remove Stock":
                                inventory.remove_stock(product["id"], quantity, reason)
                                st.success(f"Removed {quantity} units.")
                            else:
                                inventory.update_quantity(product["id"], quantity, reason)
                                st.success(f"Updated quantity to {quantity}.")
                            refresh_page()
                        except ValueError as e:
                            st.error(f"Error: {str(e)}")
                else:
                    st.warning("Product not found in inventory")
                    st.info("Would you like to add this product?")
            else:
                st.error("Invalid barcode format")

    with tab2:
        render_heading(3, "info", "Barcode Validation Tool")

        test_barcode = st.text_input("Enter barcode to validate:", key="validate_barcode")

        if test_barcode:
            result = BarcodeScanner.scan_barcode(test_barcode)

            st.write("**Scan Results:**")
            st.json(
                {
                    "Raw Barcode": result["raw_barcode"],
                    "Format Detected": result["format"],
                    "Is Valid": result["is_valid"],
                    "Checksum Valid": result["checksum_valid"],
                }
            )


def show_stock_movements(inventory):
    """Display stock movements history."""
    render_heading(2, "chart", "Stock Movements")

    products = inventory.get_all_products()

    if products:
        selected_product = st.selectbox(
            "Select Product", options=products, format_func=lambda p: f"{p['name']} (ID: {p['id']})"
        )

        movements = inventory.get_stock_movements(selected_product["id"])

        if movements:
            st.subheader(f"Movements for {selected_product['name']}")

            # Display movements
            st.dataframe(
                data=[
                    {
                        "ID": m["id"],
                        "Type": m["movement_type"],
                        "Quantity": m["quantity"],
                        "Reason": m["reason"] or "-",
                        "Reference": m["reference_id"] or "-",
                        "Timestamp": m["timestamp"],
                    }
                    for m in movements
                ],
                use_container_width=True,
                hide_index=True,
            )

            # Export option
            if st.button("Export Movements to CSV"):
                try:
                    file_path = CSVExporter.export_stock_movements(movements)
                    st.success(f"Exported to {file_path}.")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.info("No movements recorded for this product")
    else:
        st.info("No products in inventory")


def show_alerts(inventory):
    """Display alerts page."""
    render_heading(2, "alert-circle", "Alerts")

    alerts = inventory.get_active_alerts()

    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("Refresh"):
            refresh_page()

    if alerts:
        render_heading(3, "alert-circle", f"Active Alerts ({len(alerts)})")

        for alert in alerts:
            with st.container():
                col1, col2 = st.columns([4, 1])

                with col1:
                    tone = "danger" if alert["alert_type"] == "OUT_OF_STOCK" else "warning"
                    icon = "alert-circle" if tone == "danger" else "alert-triangle"
                    label = "Out of stock" if tone == "danger" else "Low stock"
                    product_name = html.escape(alert["product_name"])
                    st.markdown(
                        (
                            f'<div class="alert-entry alert-entry--{tone}">'
                            f'<div class="alert-entry__content">'
                            f"{icon_markup(icon, decorative=True, size=20)}"
                            f" <strong>{product_name}</strong> (ID: {alert['product_id']})<br>"
                            f"{status_badge(label, 'danger' if tone == 'danger' else 'warning')}"
                            f" {html.escape(alert['message'])}"
                            f"<span class=\"alert-entry__timestamp\">Created: {html.escape(str(alert['created_at']))}</span>"
                            f"</div></div>"
                        ),
                        unsafe_allow_html=True,
                    )

                with col2:
                    if st.button("Resolve alert", key=f"resolve_{alert['id']}"):
                        inventory.resolve_alert(alert["id"])
                        st.success("Alert resolved.")
                        refresh_page()

                st.divider()
    else:
        st.success("No active alerts - inventory is healthy.")


def show_reports(inventory):
    """Display reports and export functionality."""
    render_heading(2, "file", "Reports & Exports")

    tab1, tab2, tab3 = st.tabs(["Export Inventory", "Low Stock Report", "Summary Report"])

    with tab1:
        render_heading(3, "file", "Export All Products")

        products = inventory.get_all_products()

        if products:
            if st.button("Export to CSV", key="export_all"):
                try:
                    file_path = CSVExporter.export_products(products)
                    st.success(f"Exported to {file_path}.")
                    with open(file_path, "r") as f:
                        st.download_button(
                            label="Download CSV",
                            data=f.read(),
                            file_name=Path(file_path).name,
                            mime="text/csv",
                        )
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.info("No products to export")

    with tab2:
        render_heading(3, "alert-triangle", "Low Stock Products Report")

        low_stock = inventory.get_low_stock_products()

        if low_stock:
            if st.button("Export Low Stock Report", key="export_low_stock"):
                try:
                    file_path = CSVExporter.export_low_stock(low_stock)
                    st.success(f"Exported to {file_path}.")
                    with open(file_path, "r") as f:
                        st.download_button(
                            label="Download CSV",
                            data=f.read(),
                            file_name=Path(file_path).name,
                            mime="text/csv",
                        )
                except Exception as e:
                    st.error(f"Error: {str(e)}")

            # Display preview
            st.dataframe(
                data=[
                    {
                        "Name": p["name"],
                        "Current Stock": p["quantity"],
                        "Reorder Level": p["reorder_level"],
                        "Deficit": p["reorder_level"] - p["quantity"],
                        "Category": p["category"] or "-",
                    }
                    for p in low_stock
                ],
                use_container_width=True,
                hide_index=True,
            )
        else:
            st.success("No low stock products.")

    with tab3:
        render_heading(3, "chart", "Inventory Summary Report")

        summary = inventory.get_inventory_summary()

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Total Products", summary["total_products"])
            st.metric("Total Items", f"{summary['total_items']:,}")
            st.metric("Inventory Value", f"${summary['total_value']:,.2f}")

        with col2:
            st.metric("Low Stock Count", summary["low_stock_count"])
            st.metric("Out of Stock", summary["out_of_stock_count"])
            avg_value = (
                summary["total_value"] / summary["total_products"]
                if summary["total_products"] > 0
                else 0
            )
            st.metric("Avg Product Value", f"${avg_value:,.2f}")


def show_settings():
    """Display settings page."""
    render_heading(2, "wrench", "Settings")

    render_heading(3, "info", "Database Information")

    db_path = "data/inventory.db"

    if os.path.exists(db_path):
        size_mb = os.path.getsize(db_path) / (1024 * 1024)
        st.write(f"Database Path: `{db_path}`")
        st.write(f"Database Size: {size_mb:.2f} MB")
        st.write(f"Last Modified: {datetime.fromtimestamp(os.path.getmtime(db_path))}")
    else:
        st.info("Database not created yet")

    st.divider()

    render_heading(3, "file", "Data Export")

    inventory = get_inventory()
    products = inventory.get_all_products()

    if st.button("Export Complete Inventory", type="primary"):
        try:
            file_path = CSVExporter.export_products(products)
            st.success(f"Exported to {file_path}.")
        except Exception as e:
            st.error(f"Error: {str(e)}")

    st.divider()

    render_heading(3, "info", "About")
    st.write(
        """
    **Inventory Management System v1.0**
    
    A comprehensive inventory tracking solution with:
    - Real-time stock level monitoring
    - Low stock alerts
    - Barcode scanning integration
    - Stock movement history
    - CSV export functionality
    - Streamlit-based GUI
    - SQLite database backend
    """
    )


if __name__ == "__main__":
    main()
