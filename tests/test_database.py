"""Tests for database module."""
import pytest
import sqlite3
import os
from pathlib import Path
from src.database import Database


@pytest.fixture
def test_db():
    """Create a test database."""
    db_path = "data/test_inventory.db"
    # Remove if exists
    if os.path.exists(db_path):
        os.remove(db_path)
    
    db = Database(db_path)
    yield db
    
    # Cleanup
    if os.path.exists(db_path):
        os.remove(db_path)


class TestDatabase:
    """Test Database class."""
    
    def test_init_creates_database(self, test_db):
        """Test database initialization."""
        assert os.path.exists("data/test_inventory.db")
    
    def test_get_connection(self, test_db):
        """Test getting database connection."""
        conn = test_db.get_connection()
        assert conn is not None
        conn.close()
    
    def test_add_product(self, test_db):
        """Test adding a product."""
        product_id = test_db.add_product(
            barcode="123456789012",
            name="Test Product",
            quantity=10,
            reorder_level=5,
            unit_price=29.99,
            description="A test product",
            category="Electronics"
        )
        
        assert product_id is not None
        assert isinstance(product_id, int)
        
        # Verify product was added
        product = test_db.get_product(product_id)
        assert product['name'] == "Test Product"
        assert product['barcode'] == "123456789012"
        assert product['quantity'] == 10
    
    def test_add_duplicate_barcode(self, test_db):
        """Test adding product with duplicate barcode."""
        test_db.add_product("123456789012", "Product 1", 10)
        
        with pytest.raises(ValueError):
            test_db.add_product("123456789012", "Product 2", 20)
    
    def test_get_product(self, test_db):
        """Test retrieving a product."""
        product_id = test_db.add_product("123456789012", "Test Product", 15)
        product = test_db.get_product(product_id)
        
        assert product is not None
        assert product['name'] == "Test Product"
        assert product['quantity'] == 15
    
    def test_get_product_not_found(self, test_db):
        """Test retrieving non-existent product."""
        product = test_db.get_product(9999)
        assert product is None
    
    def test_get_product_by_barcode(self, test_db):
        """Test retrieving product by barcode."""
        test_db.add_product("123456789012", "Test Product", 15)
        product = test_db.get_product_by_barcode("123456789012")
        
        assert product is not None
        assert product['name'] == "Test Product"
    
    def test_get_all_products(self, test_db):
        """Test retrieving all products."""
        test_db.add_product("123456789012", "Product 1", 10)
        test_db.add_product("123456789013", "Product 2", 20)
        test_db.add_product("123456789014", "Product 3", 30)
        
        products = test_db.get_all_products()
        assert len(products) == 3
    
    def test_update_quantity(self, test_db):
        """Test updating product quantity."""
        product_id = test_db.add_product("123456789012", "Test Product", 10)
        
        success = test_db.update_quantity(product_id, 20)
        assert success is True
        
        product = test_db.get_product(product_id)
        assert product['quantity'] == 20
    
    def test_get_low_stock_products(self, test_db):
        """Test retrieving low stock products."""
        test_db.add_product("123456789012", "Product 1", 5, reorder_level=10)
        test_db.add_product("123456789013", "Product 2", 15, reorder_level=10)
        test_db.add_product("123456789014", "Product 3", 8, reorder_level=10)
        
        low_stock = test_db.get_low_stock_products()
        assert len(low_stock) == 2
    
    def test_get_stock_movements(self, test_db):
        """Test retrieving stock movements."""
        product_id = test_db.add_product("123456789012", "Test Product", 10)
        test_db.update_quantity(product_id, 20, "IN", "Restock")
        test_db.update_quantity(product_id, 15, "OUT", "Sale")
        
        movements = test_db.get_stock_movements(product_id)
        assert len(movements) >= 3  # Initial + 2 updates
    
    def test_create_alert(self, test_db):
        """Test creating an alert."""
        product_id = test_db.add_product("123456789012", "Test Product", 10)
        
        alert_id = test_db.create_alert(
            product_id,
            "LOW_STOCK",
            "Stock level is low"
        )
        
        assert alert_id is not None
    
    def test_get_active_alerts(self, test_db):
        """Test retrieving active alerts."""
        product_id = test_db.add_product("123456789012", "Test Product", 5, reorder_level=10)
        test_db.create_alert(product_id, "LOW_STOCK", "Stock level is low")
        
        alerts = test_db.get_active_alerts()
        assert len(alerts) >= 1
    
    def test_resolve_alert(self, test_db):
        """Test resolving an alert."""
        product_id = test_db.add_product("123456789012", "Test Product", 5, reorder_level=10)
        alert_id = test_db.create_alert(product_id, "LOW_STOCK", "Stock level is low")
        
        success = test_db.resolve_alert(alert_id)
        assert success is True
        
        # Verify alert is resolved
        conn = test_db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT is_resolved FROM alerts WHERE id = ?', (alert_id,))
        result = cursor.fetchone()
        conn.close()
        assert result[0] == 1
    
    def test_delete_product(self, test_db):
        """Test deleting a product."""
        product_id = test_db.add_product("123456789012", "Test Product", 10)
        
        success = test_db.delete_product(product_id)
        assert success is True
        
        # Verify product is deleted
        product = test_db.get_product(product_id)
        assert product is None
    
    def test_search_products(self, test_db):
        """Test searching products."""
        test_db.add_product("123456789012", "Laptop", 5, category="Electronics")
        test_db.add_product("123456789013", "Mouse", 20, category="Electronics")
        test_db.add_product("987654321098", "Desk", 3, category="Furniture")
        
        # Search by name
        results = test_db.search_products("Laptop")
        assert len(results) == 1
        assert results[0]['name'] == "Laptop"
        
        # Search by category
        results = test_db.search_products("Electronics")
        assert len(results) == 2
        
        # Search by barcode
        results = test_db.search_products("987654321098")
        assert len(results) == 1
