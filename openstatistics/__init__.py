"""OpenStatistics public API."""

from .core.statistics import (
    mean,
    variance,
    stddev,
    covariance,
    correlation,
    two_sample_ttest,
    proportion_ztest,
)
from .core.evaluation import (
    accuracy,
    precision_recall_f1,
    mean_absolute_error,
    mean_squared_error,
)
from .core.experiment import Summary, ab_test_summary, proportion_lift
from .core.exceptions import (
    OpenStatisticsError,
    InvalidInputError,
    NotEnoughDataError,
    ConfigurationError,
    DependencyUnavailableError,
)

__all__ = [
    # statistics
    "mean",
    "variance",
    "stddev",
    "covariance",
    "correlation",
    "two_sample_ttest",
    "proportion_ztest",
    # evaluation
    "accuracy",
    "precision_recall_f1",
    "mean_absolute_error",
    "mean_squared_error",
    # experiments
    "Summary",
    "ab_test_summary",
    "proportion_lift",
    # exceptions
    "OpenStatisticsError",
    "InvalidInputError",
    "NotEnoughDataError",
    "ConfigurationError",
    "DependencyUnavailableError",
]
