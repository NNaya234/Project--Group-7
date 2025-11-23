"""CSV export utilities for inventory data."""
import csv
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime


class CSVExporter:
    """Handle CSV export operations for inventory data."""
    
    @staticmethod
    def export_products(products: List[Dict], file_path: str = None) -> str:
        """Export products to CSV file.
        
        Args:
            products: List of product dictionaries
            file_path: Optional output file path. Defaults to data/export_products_TIMESTAMP.csv
            
        Returns:
            Path to exported file
        """
        if file_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_path = f"data/export_products_{timestamp}.csv"
        
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)
        
        if not products:
            raise ValueError("No products to export")
        
        fieldnames = ['ID', 'Barcode', 'Name', 'Description', 'Quantity', 
                     'Reorder Level', 'Unit Price', 'Category', 'Total Value', 
                     'Created At', 'Updated At']
        
        with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            for product in products:
                writer.writerow({
                    'ID': product['id'],
                    'Barcode': product['barcode'],
                    'Name': product['name'],
                    'Description': product['description'] or '',
                    'Quantity': product['quantity'],
                    'Reorder Level': product['reorder_level'],
                    'Unit Price': f"${product['unit_price']:.2f}",
                    'Category': product['category'] or '',
                    'Total Value': f"${product['quantity'] * product['unit_price']:.2f}",
                    'Created At': product['created_at'],
                    'Updated At': product['updated_at'],
                })
        
        return file_path
    
    @staticmethod
    def export_low_stock(products: List[Dict], file_path: str = None) -> str:
        """Export low stock products to CSV file.
        
        Args:
            products: List of low stock product dictionaries
            file_path: Optional output file path
            
        Returns:
            Path to exported file
        """
        if file_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_path = f"data/export_low_stock_{timestamp}.csv"
        
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)
        
        if not products:
            raise ValueError("No low stock products to export")
        
        fieldnames = ['ID', 'Barcode', 'Name', 'Current Stock', 'Reorder Level', 
                     'Stock Deficit', 'Category']
        
        with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            for product in products:
                deficit = product['reorder_level'] - product['quantity']
                writer.writerow({
                    'ID': product['id'],
                    'Barcode': product['barcode'],
                    'Name': product['name'],
                    'Current Stock': product['quantity'],
                    'Reorder Level': product['reorder_level'],
                    'Stock Deficit': deficit,
                    'Category': product['category'] or '',
                })
        
        return file_path
    
    @staticmethod
    def export_stock_movements(movements: List[Dict], file_path: str = None) -> str:
        """Export stock movements to CSV file.
        
        Args:
            movements: List of stock movement dictionaries
            file_path: Optional output file path
            
        Returns:
            Path to exported file
        """
        if file_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_path = f"data/export_movements_{timestamp}.csv"
        
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)
        
        if not movements:
            raise ValueError("No movements to export")
        
        fieldnames = ['Movement ID', 'Product ID', 'Type', 'Quantity', 'Reason', 
                     'Reference ID', 'Timestamp']
        
        with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            for movement in movements:
                writer.writerow({
                    'Movement ID': movement['id'],
                    'Product ID': movement['product_id'],
                    'Type': movement['movement_type'],
                    'Quantity': movement['quantity'],
                    'Reason': movement['reason'] or '',
                    'Reference ID': movement['reference_id'] or '',
                    'Timestamp': movement['timestamp'],
                })
        
        return file_path
    
    @staticmethod
    def export_alerts(alerts: List[Dict], file_path: str = None) -> str:
        """Export alerts to CSV file.
        
        Args:
            alerts: List of alert dictionaries
            file_path: Optional output file path
            
        Returns:
            Path to exported file
        """
        if file_path is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            file_path = f"data/export_alerts_{timestamp}.csv"
        
        Path(file_path).parent.mkdir(parents=True, exist_ok=True)
        
        if not alerts:
            raise ValueError("No alerts to export")
        
        fieldnames = ['Alert ID', 'Product', 'Type', 'Message', 'Status', 
                     'Created At', 'Resolved At']
        
        with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            
            for alert in alerts:
                status = "Resolved" if alert['is_resolved'] else "Active"
                writer.writerow({
                    'Alert ID': alert['id'],
                    'Product': alert.get('product_name', 'Unknown'),
                    'Type': alert['alert_type'],
                    'Message': alert['message'],
                    'Status': status,
                    'Created At': alert['created_at'],
                    'Resolved At': alert['resolved_at'] or '',
                })
        
        return file_path
