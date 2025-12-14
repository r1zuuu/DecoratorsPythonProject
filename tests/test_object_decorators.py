import unittest
from typing import List

from src.base import ExecutionTimesBaseStatistics, StatisticsLogger
from src.object_decorators import (
    StatisticsLoggerDecorator,
    WithMeanStatisticsLogger,
    WithSummaryStatisticsLogger
)


class TestWithMeanStatisticsLogger(unittest.TestCase):
    
    def setUp(self) -> None:
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.base_stats = ExecutionTimesBaseStatistics(self.times)
        self.decorated = WithMeanStatisticsLogger(self.base_stats)
    
    def test_is_statistics_logger(self) -> None:
        self.assertIsInstance(self.decorated, StatisticsLogger)
    
    def test_display_includes_mean(self) -> None:
        output = self.decorated.display()
        self.assertIn("Mean: 0.2500s", output)
    
    def test_display_includes_individual_results(self) -> None:
        output = self.decorated.display()
        self.assertIn("Individual Results:", output)
    
    def test_mean_appears_before_individual(self) -> None:
        output = self.decorated.display()
        mean_pos = output.find("Mean:")
        individual_pos = output.find("Individual Results:")
        self.assertLess(mean_pos, individual_pos)
    
    def test_get_execution_times_delegates(self) -> None:
        self.assertEqual(self.decorated.get_execution_times(), self.times)
    
    def test_empty_data_handling(self) -> None:
        empty_decorated = WithMeanStatisticsLogger(ExecutionTimesBaseStatistics([]))
        output = empty_decorated.display()
        self.assertEqual(output, "No execution times recorded.")


class TestWithSummaryStatisticsLogger(unittest.TestCase):
    
    def setUp(self) -> None:
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.base_stats = ExecutionTimesBaseStatistics(self.times)
        self.decorated = WithSummaryStatisticsLogger(self.base_stats)
    
    def test_is_statistics_logger(self) -> None:
        self.assertIsInstance(self.decorated, StatisticsLogger)
    
    def test_display_includes_count(self) -> None:
        output = self.decorated.display()
        self.assertIn("Count: 4", output)
    
    def test_display_includes_sum(self) -> None:
        output = self.decorated.display()
        self.assertIn("Sum: 1.0000s", output)
    
    def test_display_includes_min(self) -> None:
        output = self.decorated.display()
        self.assertIn("Min: 0.1000s", output)
    
    def test_display_includes_max(self) -> None:
        output = self.decorated.display()
        self.assertIn("Max: 0.4000s", output)
    
    def test_summary_appears_before_individual(self) -> None:
        output = self.decorated.display()
        summary_pos = output.find("Summary Statistics:")
        individual_pos = output.find("Individual Results:")
        self.assertLess(summary_pos, individual_pos)
    
    def test_empty_data_handling(self) -> None:
        empty_decorated = WithSummaryStatisticsLogger(ExecutionTimesBaseStatistics([]))
        output = empty_decorated.display()
        self.assertEqual(output, "No execution times recorded.")


class TestDecoratorChaining(unittest.TestCase):
    
    def setUp(self) -> None:
        self.times: List[float] = [0.1, 0.2, 0.3, 0.4]
        self.base_stats = ExecutionTimesBaseStatistics(self.times)
    
    def test_mean_then_summary(self) -> None:
        decorated = WithMeanStatisticsLogger(
            WithSummaryStatisticsLogger(self.base_stats)
        )
        output = decorated.display()
        
        self.assertIn("Mean:", output)
        self.assertIn("Summary Statistics:", output)
        self.assertIn("Individual Results:", output)
        
        mean_pos = output.find("Mean:")
        summary_pos = output.find("Summary Statistics:")
        self.assertLess(mean_pos, summary_pos)
    
    def test_summary_then_mean(self) -> None:
        decorated = WithSummaryStatisticsLogger(
            WithMeanStatisticsLogger(self.base_stats)
        )
        output = decorated.display()
        
        self.assertIn("Mean:", output)
        self.assertIn("Summary Statistics:", output)
        self.assertIn("Individual Results:", output)
        
        summary_pos = output.find("Summary Statistics:")
        mean_pos = output.find("Mean:")
        self.assertLess(summary_pos, mean_pos)
    
    def test_get_execution_times_through_chain(self) -> None:
        decorated = WithMeanStatisticsLogger(
            WithSummaryStatisticsLogger(self.base_stats)
        )
        self.assertEqual(decorated.get_execution_times(), self.times)


if __name__ == "__main__":
    unittest.main()
