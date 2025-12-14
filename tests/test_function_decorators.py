import unittest
from typing import List

from src.base import ExecutionTimesBaseStatistics
from src.function_decorators import (
    with_mean_statistics,
    with_summary_statistics,
    with_mean_and_summary_statistics
)


class ExecutionTimesWithMeanTest(ExecutionTimesBaseStatistics):
    
    @with_mean_statistics
    def display(self) -> str:
        return super().display()


class ExecutionTimesWithSummaryTest(ExecutionTimesBaseStatistics):
    
    @with_summary_statistics
    def display(self) -> str:
        return super().display()


class ExecutionTimesWithBothTest(ExecutionTimesBaseStatistics):
    
    @with_mean_and_summary_statistics
    def display(self) -> str:
        return super().display()


class ExecutionTimesStackedDecoratorsTest(ExecutionTimesBaseStatistics):
    
    @with_mean_statistics
    @with_summary_statistics
    def display(self) -> str:
        return super().display()


class TestWithMeanStatistics(unittest.TestCase):
    
    def setUp(self) -> None:
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.stats = ExecutionTimesWithMeanTest(self.times)
    
    def test_display_includes_mean(self) -> None:
        output = self.stats.display()
        self.assertIn("Mean: 0.2500s", output)
    
    def test_display_includes_individual_results(self) -> None:
        output = self.stats.display()
        self.assertIn("Individual Results:", output)
    
    def test_mean_appears_before_individual(self) -> None:
        output = self.stats.display()
        mean_pos = output.find("Mean:")
        individual_pos = output.find("Individual Results:")
        self.assertLess(mean_pos, individual_pos)
    
    def test_empty_data_handling(self) -> None:
        empty_stats = ExecutionTimesWithMeanTest([])
        output = empty_stats.display()
        self.assertEqual(output, "No execution times recorded.")


class TestWithSummaryStatistics(unittest.TestCase):
    
    def setUp(self) -> None:
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.stats = ExecutionTimesWithSummaryTest(self.times)
    
    def test_display_includes_count(self) -> None:
        output = self.stats.display()
        self.assertIn("Count: 4", output)
    
    def test_display_includes_sum(self) -> None:
        output = self.stats.display()
        self.assertIn("Sum: 1.0000s", output)
    
    def test_display_includes_min(self) -> None:
        output = self.stats.display()
        self.assertIn("Min: 0.1000s", output)
    
    def test_display_includes_max(self) -> None:
        output = self.stats.display()
        self.assertIn("Max: 0.4000s", output)
    
    def test_summary_appears_before_individual(self) -> None:
        output = self.stats.display()
        summary_pos = output.find("Summary Statistics:")
        individual_pos = output.find("Individual Results:")
        self.assertLess(summary_pos, individual_pos)
    
    def test_empty_data_handling(self) -> None:
        empty_stats = ExecutionTimesWithSummaryTest([])
        output = empty_stats.display()
        self.assertEqual(output, "No execution times recorded.")


class TestCombinedDecorator(unittest.TestCase):
    
    def setUp(self) -> None:
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.stats = ExecutionTimesWithBothTest(self.times)
    
    def test_display_includes_all_statistics(self) -> None:
        output = self.stats.display()
        self.assertIn("Mean:", output)
        self.assertIn("Count:", output)
        self.assertIn("Sum:", output)
        self.assertIn("Min:", output)
        self.assertIn("Max:", output)
        self.assertIn("Individual Results:", output)


class TestStackedDecorators(unittest.TestCase):
    
    def setUp(self) -> None:
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.stats = ExecutionTimesStackedDecoratorsTest(self.times)
    
    def test_display_includes_all_statistics(self) -> None:
        output = self.stats.display()
        self.assertIn("Mean:", output)
        self.assertIn("Summary Statistics:", output)
        self.assertIn("Individual Results:", output)
    
    def test_decorator_order(self) -> None:
        output = self.stats.display()
        mean_pos = output.find("Mean:")
        summary_pos = output.find("Summary Statistics:")
        self.assertLess(mean_pos, summary_pos)


if __name__ == "__main__":
    unittest.main()
