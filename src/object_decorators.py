from abc import ABC
from typing import List

from src.base import StatisticsLogger


class StatisticsLoggerDecorator(StatisticsLogger, ABC):
    
    def __init__(self, wrapped: StatisticsLogger) -> None:
        self._wrapped: StatisticsLogger = wrapped
    
    def get_execution_times(self) -> List[float]:
        return self._wrapped.get_execution_times()


class WithMeanStatisticsLogger(StatisticsLoggerDecorator):
    
    def display(self) -> str:
        execution_times = self.get_execution_times()
        
        if not execution_times:
            return self._wrapped.display()
        
        mean_value = sum(execution_times) / len(execution_times)
        mean_output = f"Mean: {mean_value:.4f}s"
        
        return f"{mean_output}\n{self._wrapped.display()}"


class WithSummaryStatisticsLogger(StatisticsLoggerDecorator):
    
    def display(self) -> str:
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
