"""Main inventory management module."""
from typing import List, Dict, Optional
from .database import Database


class InventoryManager:
    """Manages inventory operations and business logic."""
    
    def __init__(self, db_path: str = "data/inventory.db"):
        """Initialize inventory manager.
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db = Database(db_path)
    
    def add_product(self, barcode: str, name: str, quantity: int = 0,
                   reorder_level: int = 10, unit_price: float = 0.0,
                   description: str = "", category: str = "") -> Dict:
        """Add a new product to inventory.
        
        Args:
            barcode: Product barcode
            name: Product name
            quantity: Initial quantity
            reorder_level: Low stock threshold
            unit_price: Price per unit
            description: Product description
            category: Product category
            
        Returns:
            Product dictionary
            
        Raises:
            ValueError: If product already exists or invalid data
        """
        if not barcode or not name:
            raise ValueError("Barcode and name are required")
        
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")
        
        if reorder_level < 0:
            raise ValueError("Reorder level cannot be negative")
        
        product_id = self.db.add_product(
            barcode, name, quantity, reorder_level, unit_price, description, category
        )
        
        # Create alert if initial quantity is below reorder level
        if quantity <= reorder_level:
            self.db.create_alert(
                product_id,
                "LOW_STOCK",
                f"Product '{name}' stock level ({quantity}) is at or below reorder level ({reorder_level})"
            )
        
        return self.db.get_product(product_id)
    
    def get_product(self, product_id: int) -> Optional[Dict]:
        """Get product details.
        
        Args:
            product_id: Product ID
            
        Returns:
            Product dictionary or None
        """
        return self.db.get_product(product_id)
    
    def get_product_by_barcode(self, barcode: str) -> Optional[Dict]:
        """Get product by barcode (useful for barcode scanning).
        
        Args:
            barcode: Product barcode
            
        Returns:
            Product dictionary or None
        """
        return self.db.get_product_by_barcode(barcode)
    
    def get_all_products(self) -> List[Dict]:
        """Get all products.
        
        Returns:
            List of all products
        """
        return self.db.get_all_products()
    
    def search_products(self, query: str) -> List[Dict]:
        """Search products.
        
        Args:
            query: Search query
            
        Returns:
            List of matching products
        """
        if not query:
            return self.get_all_products()
        return self.db.search_products(query)
    
    def update_quantity(self, product_id: int, quantity: int, 
                       reason: str = "") -> Dict:
        """Update product quantity.
        
        Args:
            product_id: Product ID
            quantity: New quantity value
            reason: Reason for adjustment
            
        Returns:
            Updated product dictionary
            
        Raises:
            ValueError: If product not found or quantity is negative
        """
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")
        
        product = self.db.get_product(product_id)
        if not product:
            raise ValueError(f"Product with ID {product_id} not found")
        
        # Determine movement type
        old_quantity = product['quantity']
        if quantity > old_quantity:
            movement_type = "IN"
        elif quantity < old_quantity:
            movement_type = "OUT"
        else:
            movement_type = "ADJUSTMENT"
        
        self.db.update_quantity(product_id, quantity, movement_type, reason)
        
        # Check if alert needs to be created or resolved
        self._manage_stock_alerts(product_id, quantity, product['reorder_level'])
        
        return self.db.get_product(product_id)
    
    def add_stock(self, product_id: int, quantity: int, reason: str = "") -> Dict:
        """Add stock to a product.
        
        Args:
            product_id: Product ID
            quantity: Quantity to add
            reason: Reason for adding stock
            
        Returns:
            Updated product dictionary
            
        Raises:
            ValueError: If product not found or quantity is invalid
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        
        product = self.db.get_product(product_id)
        if not product:
            raise ValueError(f"Product with ID {product_id} not found")
        
        new_quantity = product['quantity'] + quantity
        return self.update_quantity(product_id, new_quantity, reason or "Stock received")
    
    def remove_stock(self, product_id: int, quantity: int, reason: str = "") -> Dict:
        """Remove stock from a product.
        
        Args:
            product_id: Product ID
            quantity: Quantity to remove
            reason: Reason for removing stock
            
        Returns:
            Updated product dictionary
            
        Raises:
            ValueError: If product not found, quantity invalid, or insufficient stock
        """
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        
        product = self.db.get_product(product_id)
        if not product:
            raise ValueError(f"Product with ID {product_id} not found")
        
        if product['quantity'] < quantity:
            raise ValueError(f"Insufficient stock. Available: {product['quantity']}, Requested: {quantity}")
        
        new_quantity = product['quantity'] - quantity
        return self.update_quantity(product_id, new_quantity, reason or "Stock removed")
    
    def get_low_stock_products(self) -> List[Dict]:
        """Get all products with low stock.
        
        Returns:
            List of low stock products
        """
        return self.db.get_low_stock_products()
    
    def get_stock_movements(self, product_id: int) -> List[Dict]:
        """Get stock movement history for a product.
        
        Args:
            product_id: Product ID
            
        Returns:
            List of stock movements
        """
        return self.db.get_stock_movements(product_id)
    
    def get_active_alerts(self) -> List[Dict]:
        """Get all active alerts.
        
        Returns:
            List of active alerts
        """
        return self.db.get_active_alerts()
    
    def resolve_alert(self, alert_id: int) -> bool:
        """Mark an alert as resolved.
        
        Args:
            alert_id: Alert ID
            
        Returns:
            True if successful
        """
        return self.db.resolve_alert(alert_id)
    
    def delete_product(self, product_id: int) -> bool:
        """Delete a product.
        
        Args:
            product_id: Product ID
            
        Returns:
            True if successful
            
        Raises:
            ValueError: If product not found
        """
        product = self.db.get_product(product_id)
        if not product:
            raise ValueError(f"Product with ID {product_id} not found")
        
        return self.db.delete_product(product_id)
    
    def get_inventory_summary(self) -> Dict:
        """Get inventory summary statistics.
        
        Returns:
            Dictionary with summary statistics
        """
        products = self.db.get_all_products()
        low_stock = self.db.get_low_stock_products()
        
        total_items = sum(p['quantity'] for p in products)
        total_value = sum(p['quantity'] * p['unit_price'] for p in products)
        
        return {
            'total_products': len(products),
            'total_items': total_items,
            'total_value': round(total_value, 2),
            'low_stock_count': len(low_stock),
            'out_of_stock_count': sum(1 for p in products if p['quantity'] == 0),
        }
    
    def _manage_stock_alerts(self, product_id: int, quantity: int, reorder_level: int) -> None:
        """Manage alerts based on stock level.
        
        Args:
            product_id: Product ID
            quantity: Current quantity
            reorder_level: Reorder level threshold
        """
        product = self.db.get_product(product_id)
        if not product:
            return
        
        # Get active alerts for this product
        active_alerts = [a for a in self.db.get_active_alerts() 
                        if a['product_id'] == product_id]
        
        if quantity <= reorder_level:
            # Check if alert already exists
            if not active_alerts:
                alert_type = "OUT_OF_STOCK" if quantity == 0 else "LOW_STOCK"
                message = f"Product '{product['name']}' stock level ({quantity}) is at or below reorder level ({reorder_level})"
                self.db.create_alert(product_id, alert_type, message)
        else:
            # Resolve any active alerts if stock is above reorder level
            for alert in active_alerts:
                self.db.resolve_alert(alert['id'])
