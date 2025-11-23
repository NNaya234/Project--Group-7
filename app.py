"""Streamlit GUI for Inventory Management System."""
import streamlit as st
from datetime import datetime
import os
from pathlib import Path

from src.inventory import InventoryManager
from src.csv_exporter import CSVExporter
from src.barcode import BarcodeScanner


# Configure page
st.set_page_config(
    page_title="Inventory Management System",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'inventory' not in st.session_state:
    st.session_state.inventory = InventoryManager()

if 'refresh_counter' not in st.session_state:
    st.session_state.refresh_counter = 0


def refresh_page():
    """Trigger page refresh."""
    st.session_state.refresh_counter += 1


def get_inventory():
    """Get inventory manager instance."""
    return st.session_state.inventory


# Custom CSS
st.markdown("""
    <style>
    .metric-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    .alert-box {
        background-color: #ffcccc;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #cc0000;
    }
    .success-box {
        background-color: #ccffcc;
        padding: 15px;
        border-radius: 8px;
        border-left: 4px solid #00cc00;
    }
    </style>
""", unsafe_allow_html=True)


def main():
    """Main application."""
    st.title("📦 Inventory Management System")
    st.markdown("---")
    
    # Sidebar navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.radio(
        "Select Page:",
        ["Dashboard", "Manage Inventory", "Barcode Scanner", "Stock Movements", 
         "Alerts", "Reports", "Settings"]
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
    st.header("Dashboard")
    
    # Get summary
    summary = inventory.get_inventory_summary()
    
    # Display metrics
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Total Products", summary['total_products'])
    
    with col2:
        st.metric("Total Items", f"{summary['total_items']:,}")
    
    with col3:
        st.metric("Inventory Value", f"${summary['total_value']:,.2f}")
    
    with col4:
        st.metric("Low Stock", summary['low_stock_count'], delta="⚠️")
    
    with col5:
        st.metric("Out of Stock", summary['out_of_stock_count'], delta="❌")
    
    st.markdown("---")
    
    # Recent alerts
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Active Alerts")
        alerts = inventory.get_active_alerts()
        if alerts:
            for alert in alerts[:5]:
                st.warning(f"**{alert['product_name']}** - {alert['message']}")
        else:
            st.success("✅ No active alerts")
    
    with col2:
        st.subheader("Low Stock Products")
        low_stock = inventory.get_low_stock_products()
        if low_stock:
            for product in low_stock[:5]:
                deficit = product['reorder_level'] - product['quantity']
                st.error(f"**{product['name']}** - Stock: {product['quantity']} "
                        f"(Need: {deficit} more)")
        else:
            st.success("✅ All products at acceptable stock levels")
    
    st.markdown("---")
    
    # Top products by value
    st.subheader("Top 5 Products by Value")
    products = inventory.get_all_products()
    products_by_value = sorted(
        products,
        key=lambda x: x['quantity'] * x['unit_price'],
        reverse=True
    )[:5]
    
    if products_by_value:
        for idx, product in enumerate(products_by_value, 1):
            value = product['quantity'] * product['unit_price']
            st.write(f"{idx}. **{product['name']}** - ${value:,.2f} "
                    f"({product['quantity']} × ${product['unit_price']:.2f})")


def show_manage_inventory(inventory):
    """Display inventory management page."""
    st.header("Manage Inventory")
    
    tab1, tab2, tab3 = st.tabs(["View Products", "Add Product", "Edit Product"])
    
    with tab1:
        st.subheader("View All Products")
        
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
                        "ID": p['id'],
                        "Barcode": p['barcode'],
                        "Name": p['name'],
                        "Quantity": p['quantity'],
                        "Reorder Level": p['reorder_level'],
                        "Unit Price": f"${p['unit_price']:.2f}",
                        "Category": p['category'] or "-",
                        "Total Value": f"${p['quantity'] * p['unit_price']:.2f}",
                    }
                    for p in products
                ],
                use_container_width=True,
                hide_index=True
            )
        else:
            st.info("No products found")
    
    with tab2:
        st.subheader("Add New Product")
        
        col1, col2 = st.columns(2)
        
        with col1:
            barcode = st.text_input("Barcode", key="new_barcode")
            name = st.text_input("Product Name", key="new_name")
            category = st.text_input("Category", key="new_category")
        
        with col2:
            quantity = st.number_input("Initial Quantity", min_value=0, value=0, key="new_qty")
            reorder_level = st.number_input("Reorder Level", min_value=0, value=10, key="new_reorder")
            unit_price = st.number_input("Unit Price ($)", min_value=0.0, value=0.0, 
                                        format="%.2f", key="new_price")
        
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
                        category=category
                    )
                    st.success(f"✅ Product added successfully (ID: {product['id']})")
                    refresh_page()
            except ValueError as e:
                st.error(f"Error: {str(e)}")
    
    with tab3:
        st.subheader("Edit Product")
        
        products = inventory.get_all_products()
        if products:
            selected_product = st.selectbox(
                "Select Product",
                options=products,
                format_func=lambda p: f"{p['name']} (ID: {p['id']}, Barcode: {p['barcode']})"
            )
            
            col1, col2 = st.columns(2)
            
            with col1:
                new_quantity = st.number_input(
                    "Quantity",
                    min_value=0,
                    value=selected_product['quantity'],
                    key="edit_qty"
                )
                new_reorder = st.number_input(
                    "Reorder Level",
                    min_value=0,
                    value=selected_product['reorder_level'],
                    key="edit_reorder"
                )
            
            with col2:
                new_price = st.number_input(
                    "Unit Price ($)",
                    min_value=0.0,
                    value=float(selected_product['unit_price']),
                    format="%.2f",
                    key="edit_price"
                )
                new_category = st.text_input(
                    "Category",
                    value=selected_product['category'] or "",
                    key="edit_category"
                )
            
            new_description = st.text_area(
                "Description",
                value=selected_product['description'] or "",
                key="edit_desc"
            )
            
            col_update, col_delete = st.columns(2)
            
            with col_update:
                if st.button("Update Product", type="primary"):
                    try:
                        inventory.update_quantity(
                            selected_product['id'],
                            new_quantity,
                            "Manual adjustment"
                        )
                        st.success("✅ Product updated successfully")
                        refresh_page()
                    except ValueError as e:
                        st.error(f"Error: {str(e)}")
            
            with col_delete:
                if st.button("Delete Product", type="secondary"):
                    try:
                        inventory.delete_product(selected_product['id'])
                        st.success("✅ Product deleted successfully")
                        refresh_page()
                    except ValueError as e:
                        st.error(f"Error: {str(e)}")
        else:
            st.info("No products in inventory yet")


def show_barcode_scanner(inventory):
    """Display barcode scanner page."""
    st.header("Barcode Scanner")
    st.markdown("Scan a barcode or enter it manually to quickly update inventory")
    
    tab1, tab2 = st.tabs(["Quick Scan", "Validate Barcode"])
    
    with tab1:
        st.subheader("Quick Inventory Update")
        
        barcode_input = st.text_input("Scan or enter barcode:", key="scan_barcode")
        
        if barcode_input:
            # Validate barcode
            scan_result = BarcodeScanner.scan_barcode(barcode_input)
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Format", scan_result['format'] or "Unknown")
            with col2:
                st.metric("Valid", "✅" if scan_result['is_valid'] else "❌")
            with col3:
                if scan_result['checksum_valid'] is not None:
                    st.metric("Checksum", "✅" if scan_result['checksum_valid'] else "❌")
            
            # Look up product
            if scan_result['is_valid']:
                product = inventory.get_product_by_barcode(barcode_input)
                
                if product:
                    st.success(f"Product Found: **{product['name']}**")
                    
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
                                inventory.add_stock(product['id'], quantity, reason)
                                st.success(f"✅ Added {quantity} units")
                            elif action == "Remove Stock":
                                inventory.remove_stock(product['id'], quantity, reason)
                                st.success(f"✅ Removed {quantity} units")
                            else:
                                inventory.update_quantity(product['id'], quantity, reason)
                                st.success(f"✅ Updated quantity to {quantity}")
                            refresh_page()
                        except ValueError as e:
                            st.error(f"Error: {str(e)}")
                else:
                    st.warning("Product not found in inventory")
                    st.info("Would you like to add this product?")
            else:
                st.error("Invalid barcode format")
    
    with tab2:
        st.subheader("Barcode Validation Tool")
        
        test_barcode = st.text_input("Enter barcode to validate:", key="validate_barcode")
        
        if test_barcode:
            result = BarcodeScanner.scan_barcode(test_barcode)
            
            st.write("**Scan Results:**")
            st.json({
                "Raw Barcode": result['raw_barcode'],
                "Format Detected": result['format'],
                "Is Valid": result['is_valid'],
                "Checksum Valid": result['checksum_valid'],
            })


def show_stock_movements(inventory):
    """Display stock movements history."""
    st.header("Stock Movements")
    
    products = inventory.get_all_products()
    
    if products:
        selected_product = st.selectbox(
            "Select Product",
            options=products,
            format_func=lambda p: f"{p['name']} (ID: {p['id']})"
        )
        
        movements = inventory.get_stock_movements(selected_product['id'])
        
        if movements:
            st.subheader(f"Movements for {selected_product['name']}")
            
            # Display movements
            st.dataframe(
                data=[
                    {
                        "ID": m['id'],
                        "Type": m['movement_type'],
                        "Quantity": m['quantity'],
                        "Reason": m['reason'] or "-",
                        "Reference": m['reference_id'] or "-",
                        "Timestamp": m['timestamp'],
                    }
                    for m in movements
                ],
                use_container_width=True,
                hide_index=True
            )
            
            # Export option
            if st.button("Export Movements to CSV"):
                try:
                    file_path = CSVExporter.export_stock_movements(movements)
                    st.success(f"✅ Exported to {file_path}")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.info("No movements recorded for this product")
    else:
        st.info("No products in inventory")


def show_alerts(inventory):
    """Display alerts page."""
    st.header("Alerts")
    
    alerts = inventory.get_active_alerts()
    
    col1, col2 = st.columns([3, 1])
    with col2:
        if st.button("Refresh"):
            refresh_page()
    
    if alerts:
        st.subheader(f"Active Alerts ({len(alerts)})")
        
        for alert in alerts:
            with st.container():
                col1, col2 = st.columns([4, 1])
                
                with col1:
                    alert_color = "🔴" if alert['alert_type'] == "OUT_OF_STOCK" else "🟡"
                    st.write(f"{alert_color} **{alert['product_name']}** (ID: {alert['product_id']})")
                    st.write(alert['message'])
                    st.caption(f"Created: {alert['created_at']}")
                
                with col2:
                    if st.button("Resolve", key=f"resolve_{alert['id']}"):
                        inventory.resolve_alert(alert['id'])
                        st.success("✅ Alert resolved")
                        refresh_page()
                
                st.divider()
    else:
        st.success("✅ No active alerts - inventory is healthy!")


def show_reports(inventory):
    """Display reports and export functionality."""
    st.header("Reports & Exports")
    
    tab1, tab2, tab3 = st.tabs(["Export Inventory", "Low Stock Report", "Summary Report"])
    
    with tab1:
        st.subheader("Export All Products")
        
        products = inventory.get_all_products()
        
        if products:
            if st.button("Export to CSV", key="export_all"):
                try:
                    file_path = CSVExporter.export_products(products)
                    st.success(f"✅ Exported to {file_path}")
                    with open(file_path, 'r') as f:
                        st.download_button(
                            label="Download CSV",
                            data=f.read(),
                            file_name=Path(file_path).name,
                            mime="text/csv"
                        )
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.info("No products to export")
    
    with tab2:
        st.subheader("Low Stock Products Report")
        
        low_stock = inventory.get_low_stock_products()
        
        if low_stock:
            if st.button("Export Low Stock Report", key="export_low_stock"):
                try:
                    file_path = CSVExporter.export_low_stock(low_stock)
                    st.success(f"✅ Exported to {file_path}")
                    with open(file_path, 'r') as f:
                        st.download_button(
                            label="Download CSV",
                            data=f.read(),
                            file_name=Path(file_path).name,
                            mime="text/csv"
                        )
                except Exception as e:
                    st.error(f"Error: {str(e)}")
            
            # Display preview
            st.dataframe(
                data=[
                    {
                        "Name": p['name'],
                        "Current Stock": p['quantity'],
                        "Reorder Level": p['reorder_level'],
                        "Deficit": p['reorder_level'] - p['quantity'],
                        "Category": p['category'] or "-",
                    }
                    for p in low_stock
                ],
                use_container_width=True,
                hide_index=True
            )
        else:
            st.success("✅ No low stock products")
    
    with tab3:
        st.subheader("Inventory Summary Report")
        
        summary = inventory.get_inventory_summary()
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Total Products", summary['total_products'])
            st.metric("Total Items", f"{summary['total_items']:,}")
            st.metric("Inventory Value", f"${summary['total_value']:,.2f}")
        
        with col2:
            st.metric("Low Stock Count", summary['low_stock_count'])
            st.metric("Out of Stock", summary['out_of_stock_count'])
            avg_value = summary['total_value'] / summary['total_products'] if summary['total_products'] > 0 else 0
            st.metric("Avg Product Value", f"${avg_value:,.2f}")


def show_settings():
    """Display settings page."""
    st.header("Settings")
    
    st.subheader("Database Information")
    
    db_path = "data/inventory.db"
    
    if os.path.exists(db_path):
        size_mb = os.path.getsize(db_path) / (1024 * 1024)
        st.write(f"Database Path: `{db_path}`")
        st.write(f"Database Size: {size_mb:.2f} MB")
        st.write(f"Last Modified: {datetime.fromtimestamp(os.path.getmtime(db_path))}")
    else:
        st.info("Database not created yet")
    
    st.divider()
    
    st.subheader("Data Export")
    
    inventory = get_inventory()
    products = inventory.get_all_products()
    
    if st.button("Export Complete Inventory", type="primary"):
        try:
            file_path = CSVExporter.export_products(products)
            st.success(f"✅ Exported to {file_path}")
        except Exception as e:
            st.error(f"Error: {str(e)}")
    
    st.divider()
    
    st.subheader("About")
    st.write("""
    **Inventory Management System v1.0**
    
    A comprehensive inventory tracking solution with:
    - Real-time stock level monitoring
    - Low stock alerts
    - Barcode scanning integration
    - Stock movement history
    - CSV export functionality
    - Streamlit-based GUI
    - SQLite database backend
    """)


if __name__ == "__main__":
    main()
