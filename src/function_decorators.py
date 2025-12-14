"""
Functional decorators for the Statistics Logger.
Implements decorator functionality using Python's function decorator syntax.
"""
from functools import wraps
from typing import Callable, List, TypeVar

T = TypeVar('T')


def with_mean_statistics(func: Callable[..., str]) -> Callable[..., str]:
    """
    Functional decorator that adds mean calculation to a display function.
    
    This decorator wraps a display function and prepends the mean of execution
    times to the output.
    
    Args:
        func: The display function to decorate. Should be a method that has
              access to get_execution_times() on self.
    
    Returns:
        Callable: The decorated function.
    
    Example:
        >>> class MyLogger:
        ...     @with_mean_statistics
        ...     def display(self) -> str:
        ...         return "Individual results..."
    """
    @wraps(func)
    def wrapper(self, *args, **kwargs) -> str:
        execution_times: List[float] = self.get_execution_times()
        original_output = func(self, *args, **kwargs)
        
        if not execution_times:
            return original_output
        
        mean_value = sum(execution_times) / len(execution_times)
        mean_output = f"Mean: {mean_value:.4f}s"
        
        return f"{mean_output}\n{original_output}"
    
    return wrapper


def with_summary_statistics(func: Callable[..., str]) -> Callable[..., str]:
    """
    Functional decorator that adds summary statistics to a display function.
    
    This decorator wraps a display function and prepends summary statistics
    (count, sum, min, max) to the output.
    
    Args:
        func: The display function to decorate. Should be a method that has
              access to get_execution_times() on self.
    
    Returns:
        Callable: The decorated function.
    
    Example:
        >>> class MyLogger:
        ...     @with_summary_statistics
        ...     def display(self) -> str:
        ...         return "Individual results..."
    """
    @wraps(func)
    def wrapper(self, *args, **kwargs) -> str:
        execution_times: List[float] = self.get_execution_times()
        original_output = func(self, *args, **kwargs)
        
        if not execution_times:
            return original_output
        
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
        
        return f"{summary_output}\n{original_output}"
    
    return wrapper


def with_mean_and_summary_statistics(func: Callable[..., str]) -> Callable[..., str]:
    """
    Functional decorator that combines mean and summary statistics.
    
    This is equivalent to applying both @with_summary_statistics and
    @with_mean_statistics decorators.
    
    Args:
        func: The display function to decorate.
    
    Returns:
        Callable: The decorated function with both statistics.
    """
    @wraps(func)
    def wrapper(self, *args, **kwargs) -> str:
        execution_times: List[float] = self.get_execution_times()
        original_output = func(self, *args, **kwargs)
        
        if not execution_times:
            return original_output
        
        # Calculate all statistics
        count = len(execution_times)
        total_sum = sum(execution_times)
        min_value = min(execution_times)
        max_value = max(execution_times)
        mean_value = total_sum / count
        
        output_lines = [
            f"Mean: {mean_value:.4f}s",
            "Summary Statistics:",
            f"  Count: {count}",
            f"  Sum: {total_sum:.4f}s",
            f"  Min: {min_value:.4f}s",
            f"  Max: {max_value:.4f}s"
        ]
        stats_output = "\n".join(output_lines)
        
        return f"{stats_output}\n{original_output}"
    
    return wrapper
