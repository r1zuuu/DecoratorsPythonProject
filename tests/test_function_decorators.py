"""
Unit tests for the functional decorators.
"""
import unittest
from typing import List

from src.base import ExecutionTimesBaseStatistics
from src.function_decorators import (
    with_mean_statistics,
    with_summary_statistics,
    with_mean_and_summary_statistics
)


class ExecutionTimesWithMeanTest(ExecutionTimesBaseStatistics):
    """Test class with mean decorator applied."""
    
    @with_mean_statistics
    def display(self) -> str:
        return super().display()


class ExecutionTimesWithSummaryTest(ExecutionTimesBaseStatistics):
    """Test class with summary decorator applied."""
    
    @with_summary_statistics
    def display(self) -> str:
        return super().display()


class ExecutionTimesWithBothTest(ExecutionTimesBaseStatistics):
    """Test class with both decorators applied."""
    
    @with_mean_and_summary_statistics
    def display(self) -> str:
        return super().display()


class ExecutionTimesStackedDecoratorsTest(ExecutionTimesBaseStatistics):
    """Test class with stacked decorators (mean on top of summary)."""
    
    @with_mean_statistics
    @with_summary_statistics
    def display(self) -> str:
        return super().display()


class TestWithMeanStatistics(unittest.TestCase):
    """Test cases for with_mean_statistics decorator."""
    
    def setUp(self) -> None:
        """Set up test data."""
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.stats = ExecutionTimesWithMeanTest(self.times)
    
    def test_display_includes_mean(self) -> None:
        """Test that display output includes mean value."""
        output = self.stats.display()
        # Mean of [0.1, 0.2, 0.3, 0.4] = 0.25
        self.assertIn("Mean: 0.2500s", output)
    
    def test_display_includes_individual_results(self) -> None:
        """Test that display output includes individual results."""
        output = self.stats.display()
        self.assertIn("Individual Results:", output)
    
    def test_mean_appears_before_individual(self) -> None:
        """Test that mean appears before individual results."""
        output = self.stats.display()
        mean_pos = output.find("Mean:")
        individual_pos = output.find("Individual Results:")
        self.assertLess(mean_pos, individual_pos)
    
    def test_empty_data_handling(self) -> None:
        """Test behavior with empty data."""
        empty_stats = ExecutionTimesWithMeanTest([])
        output = empty_stats.display()
        self.assertEqual(output, "No execution times recorded.")


class TestWithSummaryStatistics(unittest.TestCase):
    """Test cases for with_summary_statistics decorator."""
    
    def setUp(self) -> None:
        """Set up test data."""
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.stats = ExecutionTimesWithSummaryTest(self.times)
    
    def test_display_includes_count(self) -> None:
        """Test that display output includes count."""
        output = self.stats.display()
        self.assertIn("Count: 4", output)
    
    def test_display_includes_sum(self) -> None:
        """Test that display output includes sum."""
        output = self.stats.display()
        self.assertIn("Sum: 1.0000s", output)
    
    def test_display_includes_min(self) -> None:
        """Test that display output includes min."""
        output = self.stats.display()
        self.assertIn("Min: 0.1000s", output)
    
    def test_display_includes_max(self) -> None:
        """Test that display output includes max."""
        output = self.stats.display()
        self.assertIn("Max: 0.4000s", output)
    
    def test_summary_appears_before_individual(self) -> None:
        """Test that summary appears before individual results."""
        output = self.stats.display()
        summary_pos = output.find("Summary Statistics:")
        individual_pos = output.find("Individual Results:")
        self.assertLess(summary_pos, individual_pos)
    
    def test_empty_data_handling(self) -> None:
        """Test behavior with empty data."""
        empty_stats = ExecutionTimesWithSummaryTest([])
        output = empty_stats.display()
        self.assertEqual(output, "No execution times recorded.")


class TestCombinedDecorator(unittest.TestCase):
    """Test cases for with_mean_and_summary_statistics decorator."""
    
    def setUp(self) -> None:
        """Set up test data."""
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.stats = ExecutionTimesWithBothTest(self.times)
    
    def test_display_includes_all_statistics(self) -> None:
        """Test that display output includes all statistics."""
        output = self.stats.display()
        self.assertIn("Mean:", output)
        self.assertIn("Count:", output)
        self.assertIn("Sum:", output)
        self.assertIn("Min:", output)
        self.assertIn("Max:", output)
        self.assertIn("Individual Results:", output)


class TestStackedDecorators(unittest.TestCase):
    """Test cases for stacked functional decorators."""
    
    def setUp(self) -> None:
        """Set up test data."""
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.stats = ExecutionTimesStackedDecoratorsTest(self.times)
    
    def test_display_includes_all_statistics(self) -> None:
        """Test that display output includes all statistics."""
        output = self.stats.display()
        self.assertIn("Mean:", output)
        self.assertIn("Summary Statistics:", output)
        self.assertIn("Individual Results:", output)
    
    def test_decorator_order(self) -> None:
        """Test that decorator order is correct (mean first, then summary)."""
        output = self.stats.display()
        mean_pos = output.find("Mean:")
        summary_pos = output.find("Summary Statistics:")
        # @with_mean_statistics is applied last (outermost), so mean should appear first
        self.assertLess(mean_pos, summary_pos)


if __name__ == "__main__":
    unittest.main()
