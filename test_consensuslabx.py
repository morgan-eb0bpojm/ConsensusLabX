# test_consensuslabx.py
"""
Tests for ConsensusLabX module.
"""

import unittest
from consensuslabx import ConsensusLabX

class TestConsensusLabX(unittest.TestCase):
    """Test cases for ConsensusLabX class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ConsensusLabX()
        self.assertIsInstance(instance, ConsensusLabX)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ConsensusLabX()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
