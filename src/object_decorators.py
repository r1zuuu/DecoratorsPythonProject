"""
Object-oriented decorators for the Statistics Logger.
Implements the Decorator pattern using class inheritance.
"""
from abc import ABC
from typing import List

from src.base import StatisticsLogger


class StatisticsLoggerDecorator(StatisticsLogger, ABC):
    """
    Abstract base decorator class for StatisticsLogger.
    This serves as the Decorator base class in the Decorator pattern.
    """
    
    def __init__(self, wrapped: StatisticsLogger) -> None:
        """
        Initialize the decorator with a wrapped StatisticsLogger.
        
        Args:
            wrapped: The StatisticsLogger instance to decorate.
        """
        self._wrapped: StatisticsLogger = wrapped
    
    def get_execution_times(self) -> List[float]:
        """
        Delegate to the wrapped instance.
        
        Returns:
            List[float]: The list of execution times from the wrapped instance.
        """
        return self._wrapped.get_execution_times()


class WithMeanStatisticsLogger(StatisticsLoggerDecorator):
    """
    Decorator that adds mean (average) calculation to the statistics display.
    Displays the mean of execution times before the individual results.
    """
    
    def display(self) -> str:
        """
        Display the mean of execution times followed by the wrapped display.
        
        Returns:
            str: Formatted string with mean statistics and individual results.
        """
        execution_times = self.get_execution_times()
        
        if not execution_times:
            return self._wrapped.display()
        
        mean_value = sum(execution_times) / len(execution_times)
        mean_output = f"Mean: {mean_value:.4f}s"
        
        return f"{mean_output}\n{self._wrapped.display()}"


class WithSummaryStatisticsLogger(StatisticsLoggerDecorator):
    """
    Decorator that adds summary statistics to the display.
    Displays count, sum, min, and max values before the individual results.
    """
    
    def display(self) -> str:
        """
        Display summary statistics followed by the wrapped display.
        
        Returns:
            str: Formatted string with summary statistics and individual results.
        """
        execution_times = self.get_execution_times()
        
        if not execution_times:
            return self._wrapped.display()
        
        count = len(execution_times)
        total_sum = sum(execution_times)
        min_value = min(execution_times)
        max_value = max(execution_times)
        
        summary_lines = [
            "Summary Statistics:",
            f"  Count: {count}",
            f"  Sum: {total_sum:.4f}s",
            f"  Min: {min_value:.4f}s",
            f"  Max: {max_value:.4f}s"
        ]
        summary_output = "\n".join(summary_lines)
        
        return f"{summary_output}\n{self._wrapped.display()}"
