"""
Base classes for the Statistics Logger decorator pattern implementation.
"""
from abc import ABC, abstractmethod
from typing import List


class StatisticsLogger(ABC):
    """
    Abstract base class defining the interface for statistics logging.
    This serves as the Component in the Decorator pattern.
    """
    
    @abstractmethod
    def display(self) -> str:
        """
        Display the statistics.
        
        Returns:
            str: The formatted statistics output.
        """
        pass
    
    @abstractmethod
    def get_execution_times(self) -> List[float]:
        """
        Get the list of execution times.
        
        Returns:
            List[float]: The list of execution times.
        """
        pass


class ExecutionTimesBaseStatistics(StatisticsLogger):
    """
    Concrete implementation of StatisticsLogger that stores and displays
    execution times. This serves as the ConcreteComponent in the Decorator pattern.
    """
    
    def __init__(self, execution_times: List[float] | None = None) -> None:
        """
        Initialize the statistics logger with execution times.
        
        Args:
            execution_times: Optional list of execution times. Defaults to empty list.
        """
        self._execution_times: List[float] = execution_times if execution_times is not None else []
    
    def display(self) -> str:
        """
        Display individual execution times.
        
        Returns:
            str: Formatted string with individual execution times.
        """
        if not self._execution_times:
            return "No execution times recorded."
        
        lines = ["Individual Results:"]
        for i, time in enumerate(self._execution_times, 1):
            lines.append(f"  {i}. {time:.4f}s")
        return "\n".join(lines)
    
    def get_execution_times(self) -> List[float]:
        """
        Get the list of execution times.
        
        Returns:
            List[float]: The list of execution times.
        """
        return self._execution_times.copy()
    
    def add_execution_time(self, time: float) -> None:
        """
        Add a new execution time to the list.
        
        Args:
            time: The execution time to add.
        """
        self._execution_times.append(time)
