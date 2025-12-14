import unittest
from typing import List

from src.base import ExecutionTimesBaseStatistics, StatisticsLogger


class TestExecutionTimesBaseStatistics(unittest.TestCase):
    
    def test_initialization_with_data(self) -> None:
        times: List[float] = [0.1, 0.2, 0.3]
        stats = ExecutionTimesBaseStatistics(times)
        self.assertEqual(stats.get_execution_times(), times)
    
    def test_initialization_without_data(self) -> None:
        stats = ExecutionTimesBaseStatistics()
        self.assertEqual(stats.get_execution_times(), [])
    
    def test_initialization_with_none(self) -> None:
        stats = ExecutionTimesBaseStatistics(None)
        self.assertEqual(stats.get_execution_times(), [])
    
    def test_get_execution_times_returns_copy(self) -> None:
        times: List[float] = [0.1, 0.2, 0.3]
        stats = ExecutionTimesBaseStatistics(times)
        returned_times = stats.get_execution_times()
        returned_times.append(0.4)
        self.assertEqual(stats.get_execution_times(), times)
        self.assertNotEqual(stats.get_execution_times(), returned_times)
    
    def test_add_execution_time(self) -> None:
        stats = ExecutionTimesBaseStatistics([0.1])
        stats.add_execution_time(0.2)
        self.assertEqual(stats.get_execution_times(), [0.1, 0.2])
    
    def test_display_with_data(self) -> None:
        times: List[float] = [0.125, 0.089]
        stats = ExecutionTimesBaseStatistics(times)
        output = stats.display()
        
        self.assertIn("Individual Results:", output)
        self.assertIn("1. 0.1250s", output)
        self.assertIn("2. 0.0890s", output)
    
    def test_display_empty_data(self) -> None:
        stats = ExecutionTimesBaseStatistics([])
        output = stats.display()
        self.assertEqual(output, "No execution times recorded.")
    
    def test_is_statistics_logger(self) -> None:
        stats = ExecutionTimesBaseStatistics()
        self.assertIsInstance(stats, StatisticsLogger)


class TestStatisticsLoggerInterface(unittest.TestCase):
    
    def test_cannot_instantiate_abstract_class(self) -> None:
        with self.assertRaises(TypeError):
            StatisticsLogger()


if __name__ == "__main__":
    unittest.main()
