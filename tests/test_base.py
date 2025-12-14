"""
Unit tests for the base classes (StatisticsLogger and ExecutionTimesBaseStatistics).
"""
import unittest
from typing import List

from src.base import ExecutionTimesBaseStatistics, StatisticsLogger


class TestExecutionTimesBaseStatistics(unittest.TestCase):
    """Test cases for ExecutionTimesBaseStatistics class."""
    
    def test_initialization_with_data(self) -> None:
        """Test initialization with provided execution times."""
        times: List[float] = [0.1, 0.2, 0.3]
        stats = ExecutionTimesBaseStatistics(times)
        self.assertEqual(stats.get_execution_times(), times)
    
    def test_initialization_without_data(self) -> None:
        """Test initialization without data (empty list)."""
        stats = ExecutionTimesBaseStatistics()
        self.assertEqual(stats.get_execution_times(), [])
    
    def test_initialization_with_none(self) -> None:
        """Test initialization with None (should default to empty list)."""
        stats = ExecutionTimesBaseStatistics(None)
        self.assertEqual(stats.get_execution_times(), [])
    
    def test_get_execution_times_returns_copy(self) -> None:
        """Test that get_execution_times returns a copy, not the original list."""
        times: List[float] = [0.1, 0.2, 0.3]
        stats = ExecutionTimesBaseStatistics(times)
        returned_times = stats.get_execution_times()
        returned_times.append(0.4)
        self.assertEqual(stats.get_execution_times(), times)
        self.assertNotEqual(stats.get_execution_times(), returned_times)
    
    def test_add_execution_time(self) -> None:
        """Test adding a new execution time."""
        stats = ExecutionTimesBaseStatistics([0.1])
        stats.add_execution_time(0.2)
        self.assertEqual(stats.get_execution_times(), [0.1, 0.2])
    
    def test_display_with_data(self) -> None:
        """Test display output with execution times."""
        times: List[float] = [0.125, 0.089]
        stats = ExecutionTimesBaseStatistics(times)
        output = stats.display()
        
        self.assertIn("Individual Results:", output)
        self.assertIn("1. 0.1250s", output)
        self.assertIn("2. 0.0890s", output)
    
    def test_display_empty_data(self) -> None:
        """Test display output with empty data."""
        stats = ExecutionTimesBaseStatistics([])
        output = stats.display()
        self.assertEqual(output, "No execution times recorded.")
    
    def test_is_statistics_logger(self) -> None:
        """Test that ExecutionTimesBaseStatistics is a StatisticsLogger."""
        stats = ExecutionTimesBaseStatistics()
        self.assertIsInstance(stats, StatisticsLogger)


class TestStatisticsLoggerInterface(unittest.TestCase):
    """Test cases for the StatisticsLogger abstract interface."""
    
    def test_cannot_instantiate_abstract_class(self) -> None:
        """Test that StatisticsLogger cannot be instantiated directly."""
        with self.assertRaises(TypeError):
            StatisticsLogger()  # type: ignore


if __name__ == "__main__":
    unittest.main()
