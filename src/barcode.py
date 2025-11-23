"""Barcode scanning utilities for inventory management."""
import re
from typing import Optional, Dict


class BarcodeScanner:
    """Handle barcode scanning and validation."""
    
    # Common barcode formats
    BARCODE_FORMATS = {
        'UPC_A': r'^\d{12}$',  # 12 digits
        'UPC_E': r'^\d{8}$',   # 8 digits
        'EAN_13': r'^\d{13}$', # 13 digits
        'EAN_8': r'^\d{8}$',   # 8 digits
        'CODE_128': r'^[A-Za-z0-9\-\.]{1,}$',  # Alphanumeric
        'CODE_39': r'^[A-Z0-9\-\s\.]{1,}$',    # Limited characters
    }
    
    @staticmethod
    def validate_barcode(barcode: str) -> bool:
        """Validate barcode format.
        
        Args:
            barcode: Barcode string to validate
            
        Returns:
            True if barcode is in valid format
        """
        if not barcode or not isinstance(barcode, str):
            return False
        
        barcode = barcode.strip()
        
        # Check if barcode matches any known format
        for format_name, pattern in BarcodeScanner.BARCODE_FORMATS.items():
            if re.match(pattern, barcode):
                return True
        
        return False
    
    @staticmethod
    def detect_format(barcode: str) -> Optional[str]:
        """Detect barcode format.
        
        Args:
            barcode: Barcode string
            
        Returns:
            Detected format name or None if no match
        """
        if not barcode:
            return None
        
        barcode = barcode.strip()
        
        for format_name, pattern in BarcodeScanner.BARCODE_FORMATS.items():
            if re.match(pattern, barcode):
                return format_name
        
        return None
    
    @staticmethod
    def checksum_upc_a(barcode: str) -> bool:
        """Validate UPC-A barcode checksum.
        
        Args:
            barcode: 12-digit UPC-A barcode
            
        Returns:
            True if checksum is valid
        """
        if not re.match(r'^\d{12}$', barcode):
            return False
        
        digits = [int(d) for d in barcode]
        
        # UPC-A checksum calculation
        odd_sum = sum(digits[i] for i in range(0, 11, 2))
        even_sum = sum(digits[i] for i in range(1, 11, 2))
        
        check_digit = (10 - ((odd_sum * 3 + even_sum) % 10)) % 10
        
        return check_digit == digits[11]
    
    @staticmethod
    def checksum_ean_13(barcode: str) -> bool:
        """Validate EAN-13 barcode checksum.
        
        Args:
            barcode: 13-digit EAN-13 barcode
            
        Returns:
            True if checksum is valid
        """
        if not re.match(r'^\d{13}$', barcode):
            return False
        
        digits = [int(d) for d in barcode]
        
        # EAN-13 checksum calculation
        odd_sum = sum(digits[i] for i in range(0, 12, 2))
        even_sum = sum(digits[i] for i in range(1, 12, 2))
        
        check_digit = (10 - ((odd_sum + even_sum * 3) % 10)) % 10
        
        return check_digit == digits[12]
    
    @staticmethod
    def scan_barcode(barcode: str) -> Dict:
        """Process scanned barcode with validation and format detection.
        
        Args:
            barcode: Raw barcode input
            
        Returns:
            Dictionary with barcode info
        """
        barcode = barcode.strip() if barcode else ""
        
        result = {
            'raw_barcode': barcode,
            'is_valid': False,
            'format': None,
            'clean_barcode': barcode,
            'checksum_valid': None,
        }
        
        if not barcode:
            return result
        
        # Detect format
        detected_format = BarcodeScanner.detect_format(barcode)
        result['format'] = detected_format
        
        # Validate barcode
        if BarcodeScanner.validate_barcode(barcode):
            result['is_valid'] = True
            
            # Validate checksum if applicable
            if detected_format == 'UPC_A':
                result['checksum_valid'] = BarcodeScanner.checksum_upc_a(barcode)
            elif detected_format == 'EAN_13':
                result['checksum_valid'] = BarcodeScanner.checksum_ean_13(barcode)
        
        return result
    
    @staticmethod
    def normalize_barcode(barcode: str) -> str:
        """Normalize barcode by removing common prefixes/suffixes.
        
        Args:
            barcode: Raw barcode string
            
        Returns:
            Normalized barcode
        """
        if not barcode:
            return ""
        
        barcode = barcode.strip()
        
        # Remove common prefixes (like country codes)
        barcode = re.sub(r'^(00|01|10)\s*', '', barcode)
        
        # Remove common suffixes
        barcode = re.sub(r'\s*$', '', barcode)
        
        return barcode
