"""Tests for inventory manager module."""
import pytest
import os
from src.inventory import InventoryManager


@pytest.fixture
def inventory():
    """Create a test inventory manager."""
    db_path = "data/test_inventory_mgr.db"
    # Remove if exists
    if os.path.exists(db_path):
        os.remove(db_path)
    
    mgr = InventoryManager(db_path)
    yield mgr
    
    # Cleanup
    if os.path.exists(db_path):
        os.remove(db_path)


class TestInventoryManager:
    """Test InventoryManager class."""
    
    def test_add_product(self, inventory):
        """Test adding a product."""
        product = inventory.add_product(
            barcode="123456789012",
            name="Test Product",
            quantity=10,
            reorder_level=5,
            unit_price=29.99
        )
        
        assert product is not None
        assert product['name'] == "Test Product"
        assert product['quantity'] == 10
    
    def test_add_product_empty_barcode(self, inventory):
        """Test adding product with empty barcode."""
        with pytest.raises(ValueError):
            inventory.add_product(
                barcode="",
                name="Test Product",
                quantity=10
            )
    
    def test_add_product_empty_name(self, inventory):
        """Test adding product with empty name."""
        with pytest.raises(ValueError):
            inventory.add_product(
                barcode="123456789012",
                name="",
                quantity=10
            )
    
    def test_add_product_negative_quantity(self, inventory):
        """Test adding product with negative quantity."""
        with pytest.raises(ValueError):
            inventory.add_product(
                barcode="123456789012",
                name="Test Product",
                quantity=-5
            )
    
    def test_add_product_negative_reorder_level(self, inventory):
        """Test adding product with negative reorder level."""
        with pytest.raises(ValueError):
            inventory.add_product(
                barcode="123456789012",
                name="Test Product",
                quantity=10,
                reorder_level=-5
            )
    
    def test_add_product_low_stock_alert(self, inventory):
        """Test that alert is created when adding low stock product."""
        product = inventory.add_product(
            barcode="123456789012",
            name="Test Product",
            quantity=5,
            reorder_level=10
        )
        
        alerts = inventory.get_active_alerts()
        assert len(alerts) > 0
    
    def test_get_product(self, inventory):
        """Test getting a product."""
        added = inventory.add_product(
            barcode="123456789012",
            name="Test Product",
            quantity=10
        )
        
        product = inventory.get_product(added['id'])
        assert product['name'] == "Test Product"
    
    def test_get_product_by_barcode(self, inventory):
        """Test getting product by barcode."""
        inventory.add_product(
            barcode="123456789012",
            name="Test Product",
            quantity=10
        )
        
        product = inventory.get_product_by_barcode("123456789012")
        assert product['name'] == "Test Product"
    
    def test_get_all_products(self, inventory):
        """Test getting all products."""
        inventory.add_product("123456789012", "Product 1", 10)
        inventory.add_product("123456789013", "Product 2", 20)
        
        products = inventory.get_all_products()
        assert len(products) == 2
    
    def test_search_products(self, inventory):
        """Test searching products."""
        inventory.add_product("123456789012", "Laptop", 10)
        inventory.add_product("123456789013", "Mouse", 20)
        
        results = inventory.search_products("Laptop")
        assert len(results) == 1
        assert results[0]['name'] == "Laptop"
    
    def test_search_products_empty_query(self, inventory):
        """Test search with empty query returns all."""
        inventory.add_product("123456789012", "Product 1", 10)
        inventory.add_product("123456789013", "Product 2", 20)
        
        results = inventory.search_products("")
        assert len(results) == 2
    
    def test_add_stock(self, inventory):
        """Test adding stock."""
        product = inventory.add_product("123456789012", "Test Product", 10)
        
        updated = inventory.add_stock(product['id'], 5)
        assert updated['quantity'] == 15
    
    def test_add_stock_zero_quantity(self, inventory):
        """Test adding zero stock."""
        product = inventory.add_product("123456789012", "Test Product", 10)
        
        with pytest.raises(ValueError):
            inventory.add_stock(product['id'], 0)
    
    def test_remove_stock(self, inventory):
        """Test removing stock."""
        product = inventory.add_product("123456789012", "Test Product", 10)
        
        updated = inventory.remove_stock(product['id'], 3)
        assert updated['quantity'] == 7
    
    def test_remove_stock_insufficient(self, inventory):
        """Test removing more stock than available."""
        product = inventory.add_product("123456789012", "Test Product", 5)
        
        with pytest.raises(ValueError):
            inventory.remove_stock(product['id'], 10)
    
    def test_update_quantity(self, inventory):
        """Test updating quantity."""
        product = inventory.add_product("123456789012", "Test Product", 10)
        
        updated = inventory.update_quantity(product['id'], 20)
        assert updated['quantity'] == 20
    
    def test_update_quantity_negative(self, inventory):
        """Test updating to negative quantity."""
        product = inventory.add_product("123456789012", "Test Product", 10)
        
        with pytest.raises(ValueError):
            inventory.update_quantity(product['id'], -5)
    
    def test_get_low_stock_products(self, inventory):
        """Test getting low stock products."""
        inventory.add_product("123456789012", "Product 1", 5, reorder_level=10)
        inventory.add_product("123456789013", "Product 2", 15, reorder_level=10)
        
        low_stock = inventory.get_low_stock_products()
        assert len(low_stock) == 1
    
    def test_get_stock_movements(self, inventory):
        """Test getting stock movements."""
        product = inventory.add_product("123456789012", "Test Product", 10)
        inventory.add_stock(product['id'], 5)
        inventory.remove_stock(product['id'], 3)
        
        movements = inventory.get_stock_movements(product['id'])
        assert len(movements) >= 3
    
    def test_delete_product(self, inventory):
        """Test deleting a product."""
        product = inventory.add_product("123456789012", "Test Product", 10)
        
        success = inventory.delete_product(product['id'])
        assert success is True
        
        # Verify deleted
        retrieved = inventory.get_product(product['id'])
        assert retrieved is None
    
    def test_get_inventory_summary(self, inventory):
        """Test getting inventory summary."""
        inventory.add_product("123456789012", "Product 1", 10, unit_price=10.0)
        inventory.add_product("123456789013", "Product 2", 20, unit_price=5.0)
        
        summary = inventory.get_inventory_summary()
        
        assert summary['total_products'] == 2
        assert summary['total_items'] == 30
        assert summary['total_value'] == 200.0
    
    def test_resolve_alert(self, inventory):
        """Test resolving an alert."""
        product = inventory.add_product("123456789012", "Test Product", 5, reorder_level=10)
        
        alerts = inventory.get_active_alerts()
        assert len(alerts) > 0
        
        alert_id = alerts[0]['id']
        success = inventory.resolve_alert(alert_id)
        assert success is True
        
        # Verify resolved
        active_alerts = inventory.get_active_alerts()
        resolved_count = sum(1 for a in active_alerts if a['id'] == alert_id)
        assert resolved_count == 0
