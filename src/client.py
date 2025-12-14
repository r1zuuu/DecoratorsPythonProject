from typing import List

from src.base import ExecutionTimesBaseStatistics, StatisticsLogger
from src.object_decorators import WithMeanStatisticsLogger, WithSummaryStatisticsLogger
from src.function_decorators import (
    with_mean_statistics,
    with_summary_statistics,
    with_mean_and_summary_statistics
)


class ExecutionTimesWithMean(ExecutionTimesBaseStatistics):
    
    @with_mean_statistics
    def display(self) -> str:
        return super().display()


class ExecutionTimesWithSummary(ExecutionTimesBaseStatistics):
    
    @with_summary_statistics
    def display(self) -> str:
        return super().display()


class ExecutionTimesWithAllStats(ExecutionTimesBaseStatistics):
    
    @with_mean_and_summary_statistics
    def display(self) -> str:
        return super().display()


def demonstrate_object_decorators(execution_times: List[float]) -> None:
    print("=" * 60)
    print("OBJECT-ORIENTED DECORATORS DEMONSTRATION")
    print("=" * 60)
    
    # Base statistics without decorators
    print("\n--- Base Statistics (no decoration) ---")
    base_stats: StatisticsLogger = ExecutionTimesBaseStatistics(execution_times)
    print(base_stats.display())
    
    # With mean decorator
    print("\n--- With Mean Decorator ---")
    with_mean: StatisticsLogger = WithMeanStatisticsLogger(
        ExecutionTimesBaseStatistics(execution_times)
    )
    print(with_mean.display())
    
    # With summary decorator
    print("\n--- With Summary Decorator ---")
    with_summary: StatisticsLogger = WithSummaryStatisticsLogger(
        ExecutionTimesBaseStatistics(execution_times)
    )
    print(with_summary.display())
    
    print("\n--- With Both Decorators (Mean + Summary) ---")
    with_both: StatisticsLogger = WithMeanStatisticsLogger(
        WithSummaryStatisticsLogger(
            ExecutionTimesBaseStatistics(execution_times)
        )
    )
    print(with_both.display())
    
    print("\n--- With Both Decorators (Summary + Mean) ---")
    with_both_reversed: StatisticsLogger = WithSummaryStatisticsLogger(
        WithMeanStatisticsLogger(
            ExecutionTimesBaseStatistics(execution_times)
        )
    )
    print(with_both_reversed.display())


def demonstrate_functional_decorators(execution_times: List[float]) -> None:
    print("\n" + "=" * 60)
    print("FUNCTIONAL DECORATORS DEMONSTRATION")
    print("=" * 60)
    
    print("\n--- With Mean Decorator (Functional) ---")
    with_mean = ExecutionTimesWithMean(execution_times)
    print(with_mean.display())
    
    print("\n--- With Summary Decorator (Functional) ---")
    with_summary = ExecutionTimesWithSummary(execution_times)
    print(with_summary.display())
    
    print("\n--- With Both Decorators (Functional - Combined) ---")
    with_both = ExecutionTimesWithAllStats(execution_times)
    print(with_both.display())


def demonstrate_empty_data() -> None:
    print("\n" + "=" * 60)
    print("EMPTY DATA DEMONSTRATION")
    print("=" * 60)
    
    empty_stats = ExecutionTimesBaseStatistics([])
    print("\n--- Empty Base Statistics ---")
    print(empty_stats.display())
    
    empty_with_mean = WithMeanStatisticsLogger(ExecutionTimesBaseStatistics([]))
    print("\n--- Empty With Mean Decorator ---")
    print(empty_with_mean.display())


def main() -> None:
    sample_times: List[float] = [0.125, 0.089, 0.156, 0.201, 0.067, 0.142, 0.098]
    
    print("\n" + "#" * 60)
    print("# DECORATOR PATTERN - STATISTICS LOGGER DEMONSTRATION")
    print("#" * 60)
    print(f"\nSample execution times: {sample_times}")
    
    demonstrate_object_decorators(sample_times)
    demonstrate_functional_decorators(sample_times)
    demonstrate_empty_data()
    
    print("\n" + "#" * 60)
    print("# END OF DEMONSTRATION")
    print("#" * 60 + "\n")


if __name__ == "__main__":
    main()
