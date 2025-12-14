from abc import ABC, abstractmethod
from typing import List


class StatisticsLogger(ABC):
    
    @abstractmethod
    def display(self) -> str:
        pass
    
    @abstractmethod
    def get_execution_times(self) -> List[float]:
        pass


class ExecutionTimesBaseStatistics(StatisticsLogger):
    
    def __init__(self, execution_times: List[float] | None = None) -> None:
        self._execution_times: List[float] = execution_times if execution_times is not None else []
    
    def display(self) -> str:
        if not self._execution_times:
            return "No execution times recorded."
        
        lines = ["Individual Results:"]
        for i, time in enumerate(self._execution_times, 1):
            lines.append(f"  {i}. {time:.4f}s")
        return "\n".join(lines)
    
    def get_execution_times(self) -> List[float]:
        return self._execution_times.copy()
    
    def add_execution_time(self, time: float) -> None:
        self._execution_times.append(time)

