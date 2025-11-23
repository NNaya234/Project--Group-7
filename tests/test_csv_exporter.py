"""Tests for CSV export module."""
import pytest
import os
import csv
from pathlib import Path
from src.csv_exporter import CSVExporter


@pytest.fixture
def sample_products():
    """Create sample product data."""
    return [
        {
            'id': 1,
            'barcode': '123456789012',
            'name': 'Laptop',
            'description': 'High-performance laptop',
            'quantity': 5,
            'reorder_level': 3,
            'unit_price': 999.99,
            'category': 'Electronics',
            'created_at': '2024-01-01 10:00:00',
            'updated_at': '2024-01-02 10:00:00',
        },
        {
            'id': 2,
            'barcode': '123456789013',
            'name': 'Mouse',
            'description': 'Wireless mouse',
            'quantity': 50,
            'reorder_level': 10,
            'unit_price': 29.99,
            'category': 'Electronics',
            'created_at': '2024-01-01 10:00:00',
            'updated_at': '2024-01-02 10:00:00',
        },
    ]


@pytest.fixture
def sample_low_stock():
    """Create sample low stock product data."""
    return [
        {
            'id': 1,
            'barcode': '123456789012',
            'name': 'Laptop',
            'quantity': 2,
            'reorder_level': 3,
            'category': 'Electronics',
        },
    ]


@pytest.fixture
def sample_movements():
    """Create sample stock movement data."""
    return [
        {
            'id': 1,
            'product_id': 1,
            'movement_type': 'IN',
            'quantity': 5,
            'reason': 'Initial stock',
            'reference_id': 'INITIAL',
            'timestamp': '2024-01-01 10:00:00',
        },
        {
            'id': 2,
            'product_id': 1,
            'movement_type': 'OUT',
            'quantity': 1,
            'reason': 'Sale',
            'reference_id': 'ORDER-001',
            'timestamp': '2024-01-02 10:00:00',
        },
    ]


@pytest.fixture
def sample_alerts():
    """Create sample alert data."""
    return [
        {
            'id': 1,
            'product_id': 1,
            'product_name': 'Laptop',
            'alert_type': 'LOW_STOCK',
            'message': 'Stock level is low',
            'is_resolved': 0,
            'created_at': '2024-01-02 10:00:00',
            'resolved_at': None,
        },
    ]


class TestCSVExporter:
    """Test CSVExporter class."""
    
    def test_export_products(self, sample_products):
        """Test exporting products to CSV."""
        file_path = "data/test_products.csv"
        
        try:
            result_path = CSVExporter.export_products(sample_products, file_path)
            
            assert os.path.exists(result_path)
            
            # Verify CSV content
            with open(result_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                rows = list(reader)
                assert len(rows) == 2
                assert rows[0]['Name'] == 'Laptop'
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
    
    def test_export_products_default_path(self, sample_products):
        """Test exporting products with default path."""
        result_path = CSVExporter.export_products(sample_products)
        
        try:
            assert os.path.exists(result_path)
            assert 'export_products_' in result_path
        finally:
            if os.path.exists(result_path):
                os.remove(result_path)
    
    def test_export_products_empty_list(self):
        """Test exporting empty product list."""
        with pytest.raises(ValueError):
            CSVExporter.export_products([])
    
    def test_export_low_stock(self, sample_low_stock):
        """Test exporting low stock report."""
        file_path = "data/test_low_stock.csv"
        
        try:
            result_path = CSVExporter.export_low_stock(sample_low_stock, file_path)
            
            assert os.path.exists(result_path)
            
            # Verify CSV content
            with open(result_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                rows = list(reader)
                assert len(rows) == 1
                assert rows[0]['Name'] == 'Laptop'
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
    
    def test_export_low_stock_empty_list(self):
        """Test exporting empty low stock list."""
        with pytest.raises(ValueError):
            CSVExporter.export_low_stock([])
    
    def test_export_stock_movements(self, sample_movements):
        """Test exporting stock movements."""
        file_path = "data/test_movements.csv"
        
        try:
            result_path = CSVExporter.export_stock_movements(sample_movements, file_path)
            
            assert os.path.exists(result_path)
            
            # Verify CSV content
            with open(result_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                rows = list(reader)
                assert len(rows) == 2
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
    
    def test_export_stock_movements_empty_list(self):
        """Test exporting empty movements list."""
        with pytest.raises(ValueError):
            CSVExporter.export_stock_movements([])
    
    def test_export_alerts(self, sample_alerts):
        """Test exporting alerts."""
        file_path = "data/test_alerts.csv"
        
        try:
            result_path = CSVExporter.export_alerts(sample_alerts, file_path)
            
            assert os.path.exists(result_path)
            
            # Verify CSV content
            with open(result_path, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                rows = list(reader)
                assert len(rows) == 1
                assert rows[0]['Type'] == 'LOW_STOCK'
        finally:
            if os.path.exists(file_path):
                os.remove(file_path)
    
    def test_export_alerts_empty_list(self):
        """Test exporting empty alerts list."""
        with pytest.raises(ValueError):
            CSVExporter.export_alerts([])
