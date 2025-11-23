"""Database module for managing SQLite database operations."""
import sqlite3
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from datetime import datetime


class Database:
    """Handle all database operations for inventory management."""
    
    def __init__(self, db_path: str = "data/inventory.db"):
        """Initialize database connection.
        
        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self.init_db()
    
    def get_connection(self) -> sqlite3.Connection:
        """Get database connection with row factory."""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_db(self) -> None:
        """Initialize database tables."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Create products table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                barcode TEXT UNIQUE NOT NULL,
                name TEXT NOT NULL,
                description TEXT,
                quantity INTEGER NOT NULL DEFAULT 0,
                reorder_level INTEGER NOT NULL DEFAULT 10,
                unit_price REAL NOT NULL DEFAULT 0.0,
                category TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create stock movements table for audit trail
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS stock_movements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                movement_type TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                reason TEXT,
                reference_id TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products(id)
            )
        ''')
        
        # Create low stock alerts table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS alerts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL,
                alert_type TEXT NOT NULL,
                message TEXT NOT NULL,
                is_resolved INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                resolved_at TIMESTAMP,
                FOREIGN KEY (product_id) REFERENCES products(id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_product(self, barcode: str, name: str, quantity: int, 
                   reorder_level: int = 10, unit_price: float = 0.0, 
                   description: str = "", category: str = "") -> int:
        """Add a new product to inventory.
        
        Args:
            barcode: Product barcode
            name: Product name
            quantity: Initial quantity
            reorder_level: Threshold for low stock alert
            unit_price: Price per unit
            description: Product description
            category: Product category
            
        Returns:
            Product ID if successful
            
        Raises:
            ValueError: If barcode already exists
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute('''
                INSERT INTO products 
                (barcode, name, quantity, reorder_level, unit_price, description, category)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (barcode, name, quantity, reorder_level, unit_price, description, category))
            
            product_id = cursor.lastrowid
            
            # Log initial stock
            cursor.execute('''
                INSERT INTO stock_movements 
                (product_id, movement_type, quantity, reason, reference_id)
                VALUES (?, ?, ?, ?, ?)
            ''', (product_id, 'IN', quantity, 'Initial stock', 'INITIAL'))
            
            conn.commit()
            conn.close()
            return product_id
        except sqlite3.IntegrityError:
            conn.close()
            raise ValueError(f"Product with barcode {barcode} already exists")
    
    def get_product(self, product_id: int) -> Optional[Dict]:
        """Get product details by ID.
        
        Args:
            product_id: Product ID
            
        Returns:
            Product dictionary or None if not found
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products WHERE id = ?', (product_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def get_product_by_barcode(self, barcode: str) -> Optional[Dict]:
        """Get product details by barcode.
        
        Args:
            barcode: Product barcode
            
        Returns:
            Product dictionary or None if not found
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products WHERE barcode = ?', (barcode,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def get_all_products(self) -> List[Dict]:
        """Get all products.
        
        Returns:
            List of product dictionaries
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM products ORDER BY name')
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def update_quantity(self, product_id: int, new_quantity: int, 
                       movement_type: str = "ADJUSTMENT", reason: str = "") -> bool:
        """Update product quantity and create stock movement record.
        
        Args:
            product_id: Product ID
            new_quantity: New quantity value
            movement_type: Type of movement (IN/OUT/ADJUSTMENT)
            reason: Reason for adjustment
            
        Returns:
            True if successful
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Get current quantity
            cursor.execute('SELECT quantity FROM products WHERE id = ?', (product_id,))
            row = cursor.fetchone()
            if not row:
                return False
            
            old_quantity = row[0]
            quantity_change = new_quantity - old_quantity
            
            # Update quantity
            cursor.execute('''
                UPDATE products 
                SET quantity = ?, updated_at = CURRENT_TIMESTAMP
                WHERE id = ?
            ''', (new_quantity, product_id))
            
            # Log movement
            cursor.execute('''
                INSERT INTO stock_movements 
                (product_id, movement_type, quantity, reason)
                VALUES (?, ?, ?, ?)
            ''', (product_id, movement_type, quantity_change, reason))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            conn.close()
            raise e
    
    def get_low_stock_products(self) -> List[Dict]:
        """Get all products below reorder level.
        
        Returns:
            List of low stock product dictionaries
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM products 
            WHERE quantity <= reorder_level 
            ORDER BY quantity ASC
        ''')
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def get_stock_movements(self, product_id: int) -> List[Dict]:
        """Get stock movement history for a product.
        
        Args:
            product_id: Product ID
            
        Returns:
            List of stock movement dictionaries
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * FROM stock_movements 
            WHERE product_id = ? 
            ORDER BY timestamp DESC
        ''', (product_id,))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def create_alert(self, product_id: int, alert_type: str, message: str) -> int:
        """Create a new alert.
        
        Args:
            product_id: Product ID
            alert_type: Type of alert (LOW_STOCK, OUT_OF_STOCK)
            message: Alert message
            
        Returns:
            Alert ID
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO alerts (product_id, alert_type, message)
            VALUES (?, ?, ?)
        ''', (product_id, alert_type, message))
        alert_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return alert_id
    
    def get_active_alerts(self) -> List[Dict]:
        """Get all unresolved alerts.
        
        Returns:
            List of active alert dictionaries
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT a.*, p.name as product_name, p.quantity 
            FROM alerts a
            JOIN products p ON a.product_id = p.id
            WHERE a.is_resolved = 0
            ORDER BY a.created_at DESC
        ''')
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def resolve_alert(self, alert_id: int) -> bool:
        """Mark an alert as resolved.
        
        Args:
            alert_id: Alert ID
            
        Returns:
            True if successful
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE alerts 
            SET is_resolved = 1, resolved_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (alert_id,))
        conn.commit()
        conn.close()
        return True
    
    def delete_product(self, product_id: int) -> bool:
        """Delete a product and its associated records.
        
        Args:
            product_id: Product ID
            
        Returns:
            True if successful
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Delete related records
            cursor.execute('DELETE FROM stock_movements WHERE product_id = ?', (product_id,))
            cursor.execute('DELETE FROM alerts WHERE product_id = ?', (product_id,))
            cursor.execute('DELETE FROM products WHERE id = ?', (product_id,))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            conn.close()
            raise e
    
    def search_products(self, query: str) -> List[Dict]:
        """Search products by name, barcode, or category.
        
        Args:
            query: Search query
            
        Returns:
            List of matching product dictionaries
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        search_term = f"%{query}%"
        cursor.execute('''
            SELECT * FROM products 
            WHERE name LIKE ? OR barcode LIKE ? OR category LIKE ?
            ORDER BY name
        ''', (search_term, search_term, search_term))
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
