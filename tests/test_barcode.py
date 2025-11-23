"""Tests for barcode module."""
import pytest
from src.barcode import BarcodeScanner


class TestBarcodeScanner:
    """Test BarcodeScanner class."""
    
    def test_validate_barcode_upc_a(self):
        """Test validating UPC-A barcode."""
        assert BarcodeScanner.validate_barcode("123456789012") is True
    
    def test_validate_barcode_ean_13(self):
        """Test validating EAN-13 barcode."""
        assert BarcodeScanner.validate_barcode("1234567890128") is True
    
    def test_validate_barcode_code_128(self):
        """Test validating CODE-128 barcode."""
        assert BarcodeScanner.validate_barcode("BARCODE123") is True
    
    def test_validate_barcode_invalid(self):
        """Test validating invalid barcode."""
        assert BarcodeScanner.validate_barcode("") is False
        assert BarcodeScanner.validate_barcode("abc") is False
    
    def test_detect_format_upc_a(self):
        """Test detecting UPC-A format."""
        fmt = BarcodeScanner.detect_format("123456789012")
        assert fmt == "UPC_A"
    
    def test_detect_format_ean_13(self):
        """Test detecting EAN-13 format."""
        fmt = BarcodeScanner.detect_format("1234567890128")
        assert fmt == "EAN_13"
    
    def test_detect_format_code_128(self):
        """Test detecting CODE-128 format."""
        fmt = BarcodeScanner.detect_format("BARCODE123")
        assert fmt == "CODE_128"
    
    def test_detect_format_unknown(self):
        """Test detecting unknown format."""
        fmt = BarcodeScanner.detect_format("@#$%")
        assert fmt is None
    
    def test_checksum_upc_a_valid(self):
        """Test UPC-A checksum validation - valid."""
        # Valid UPC-A checksum
        assert BarcodeScanner.checksum_upc_a("012000000058") is True
    
    def test_checksum_upc_a_invalid(self):
        """Test UPC-A checksum validation - invalid."""
        assert BarcodeScanner.checksum_upc_a("012000000059") is False
    
    def test_checksum_ean_13_valid(self):
        """Test EAN-13 checksum validation - valid."""
        # Valid EAN-13 checksum
        assert BarcodeScanner.checksum_ean_13("5901234123457") is True
    
    def test_checksum_ean_13_invalid(self):
        """Test EAN-13 checksum validation - invalid."""
        assert BarcodeScanner.checksum_ean_13("5901234123456") is False
    
    def test_scan_barcode_valid(self):
        """Test scanning a valid barcode."""
        result = BarcodeScanner.scan_barcode("123456789012")
        
        assert result['is_valid'] is True
        assert result['format'] == "UPC_A"
        assert result['raw_barcode'] == "123456789012"
    
    def test_scan_barcode_invalid(self):
        """Test scanning an invalid barcode."""
        result = BarcodeScanner.scan_barcode("abc")
        
        assert result['is_valid'] is False
        assert result['format'] is None
    
    def test_scan_barcode_empty(self):
        """Test scanning empty barcode."""
        result = BarcodeScanner.scan_barcode("")
        
        assert result['is_valid'] is False
        assert result['format'] is None
    
    def test_normalize_barcode(self):
        """Test barcode normalization."""
        normalized = BarcodeScanner.normalize_barcode("00 12345678901")
        assert "00" not in normalized
    
    def test_normalize_empty_barcode(self):
        """Test normalizing empty barcode."""
        assert BarcodeScanner.normalize_barcode("") == ""


class TestBarcodeIntegration:
    """Integration tests for barcode scanning."""
    
    def test_full_scan_workflow_valid(self):
        """Test full scanning workflow with valid barcode."""
        barcode = "012000000058"
        
        # Validate
        is_valid = BarcodeScanner.validate_barcode(barcode)
        assert is_valid is True
        
        # Detect format
        fmt = BarcodeScanner.detect_format(barcode)
        assert fmt == "UPC_A"
        
        # Check checksum
        is_valid_checksum = BarcodeScanner.checksum_upc_a(barcode)
        assert is_valid_checksum is True
    
    def test_full_scan_workflow_various_formats(self):
        """Test scanning various barcode formats."""
        test_barcodes = [
            ("123456789012", "UPC_A"),
            ("1234567890128", "EAN_13"),
            ("BARCODE123", "CODE_128"),
        ]
        
        for barcode, expected_format in test_barcodes:
            result = BarcodeScanner.scan_barcode(barcode)
            assert result['format'] == expected_format
            assert result['is_valid'] is True
