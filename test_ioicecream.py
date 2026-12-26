# test_ioicecream.py
"""
Tests for IoIcecream module.
"""

import unittest
from ioicecream import IoIcecream

class TestIoIcecream(unittest.TestCase):
    """Test cases for IoIcecream class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = IoIcecream()
        self.assertIsInstance(instance, IoIcecream)
        
    def test_run_method(self):
        """Test the run method."""
        instance = IoIcecream()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
