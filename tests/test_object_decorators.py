"""
Unit tests for the object-oriented decorators.
"""
import unittest
from typing import List

from src.base import ExecutionTimesBaseStatistics, StatisticsLogger
from src.object_decorators import (
    StatisticsLoggerDecorator,
    WithMeanStatisticsLogger,
    WithSummaryStatisticsLogger
)


class TestWithMeanStatisticsLogger(unittest.TestCase):
    """Test cases for WithMeanStatisticsLogger decorator."""
    
    def setUp(self) -> None:
        """Set up test data."""
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.base_stats = ExecutionTimesBaseStatistics(self.times)
        self.decorated = WithMeanStatisticsLogger(self.base_stats)
    
    def test_is_statistics_logger(self) -> None:
        """Test that decorator is a StatisticsLogger."""
        self.assertIsInstance(self.decorated, StatisticsLogger)
    
    def test_display_includes_mean(self) -> None:
        """Test that display output includes mean value."""
        output = self.decorated.display()
        # Mean of [0.1, 0.2, 0.3, 0.4] = 0.25
        self.assertIn("Mean: 0.2500s", output)
    
    def test_display_includes_individual_results(self) -> None:
        """Test that display output includes individual results."""
        output = self.decorated.display()
        self.assertIn("Individual Results:", output)
    
    def test_mean_appears_before_individual(self) -> None:
        """Test that mean appears before individual results."""
        output = self.decorated.display()
        mean_pos = output.find("Mean:")
        individual_pos = output.find("Individual Results:")
        self.assertLess(mean_pos, individual_pos)
    
    def test_get_execution_times_delegates(self) -> None:
        """Test that get_execution_times delegates to wrapped instance."""
        self.assertEqual(self.decorated.get_execution_times(), self.times)
    
    def test_empty_data_handling(self) -> None:
        """Test behavior with empty data."""
        empty_decorated = WithMeanStatisticsLogger(ExecutionTimesBaseStatistics([]))
        output = empty_decorated.display()
        self.assertEqual(output, "No execution times recorded.")


class TestWithSummaryStatisticsLogger(unittest.TestCase):
    """Test cases for WithSummaryStatisticsLogger decorator."""
    
    def setUp(self) -> None:
        """Set up test data."""
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.base_stats = ExecutionTimesBaseStatistics(self.times)
        self.decorated = WithSummaryStatisticsLogger(self.base_stats)
    
    def test_is_statistics_logger(self) -> None:
        """Test that decorator is a StatisticsLogger."""
        self.assertIsInstance(self.decorated, StatisticsLogger)
    
    def test_display_includes_count(self) -> None:
        """Test that display output includes count."""
        output = self.decorated.display()
        self.assertIn("Count: 4", output)
    
    def test_display_includes_sum(self) -> None:
        """Test that display output includes sum."""
        output = self.decorated.display()
        # Sum of [0.1, 0.2, 0.3, 0.4] = 1.0
        self.assertIn("Sum: 1.0000s", output)
    
    def test_display_includes_min(self) -> None:
        """Test that display output includes min."""
        output = self.decorated.display()
        self.assertIn("Min: 0.1000s", output)
    
    def test_display_includes_max(self) -> None:
        """Test that display output includes max."""
        output = self.decorated.display()
        self.assertIn("Max: 0.4000s", output)
    
    def test_summary_appears_before_individual(self) -> None:
        """Test that summary appears before individual results."""
        output = self.decorated.display()
        summary_pos = output.find("Summary Statistics:")
        individual_pos = output.find("Individual Results:")
        self.assertLess(summary_pos, individual_pos)
    
    def test_empty_data_handling(self) -> None:
        """Test behavior with empty data."""
        empty_decorated = WithSummaryStatisticsLogger(ExecutionTimesBaseStatistics([]))
        output = empty_decorated.display()
        self.assertEqual(output, "No execution times recorded.")


class TestDecoratorChaining(unittest.TestCase):
    """Test cases for chaining multiple decorators."""
    
    def setUp(self) -> None:
        """Set up test data."""
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.base_stats = ExecutionTimesBaseStatistics(self.times)
    
    def test_mean_then_summary(self) -> None:
        """Test chaining Mean -> Summary decorators."""
        decorated = WithMeanStatisticsLogger(
            WithSummaryStatisticsLogger(self.base_stats)
        )
        output = decorated.display()
        
        # All statistics should be present
        self.assertIn("Mean:", output)
        self.assertIn("Summary Statistics:", output)
        self.assertIn("Individual Results:", output)
        
        # Mean should appear first
        mean_pos = output.find("Mean:")
        summary_pos = output.find("Summary Statistics:")
        self.assertLess(mean_pos, summary_pos)
    
    def test_summary_then_mean(self) -> None:
        """Test chaining Summary -> Mean decorators."""
        decorated = WithSummaryStatisticsLogger(
            WithMeanStatisticsLogger(self.base_stats)
        )
        output = decorated.display()
        
        # All statistics should be present
        self.assertIn("Mean:", output)
        self.assertIn("Summary Statistics:", output)
        self.assertIn("Individual Results:", output)
        
        # Summary should appear first
        summary_pos = output.find("Summary Statistics:")
        mean_pos = output.find("Mean:")
        self.assertLess(summary_pos, mean_pos)
    
    def test_get_execution_times_through_chain(self) -> None:
        """Test that get_execution_times works through decorator chain."""
        decorated = WithMeanStatisticsLogger(
            WithSummaryStatisticsLogger(self.base_stats)
        )
        self.assertEqual(decorated.get_execution_times(), self.times)


if __name__ == "__main__":
    unittest.main()
