"""Custom exception types for OpenStatistics.

These exceptions provide more explicit failure modes across the library so that
applications can catch and handle them with precision.
"""

from __future__ import annotations


class OpenStatisticsError(Exception):
    """Base exception for all library errors."""


class InvalidInputError(OpenStatisticsError):
    """Raised when function inputs are invalid or inconsistent."""


class NotEnoughDataError(OpenStatisticsError):
    """Raised when there is insufficient data to compute a statistic."""


class ConfigurationError(OpenStatisticsError):
    """Raised for configuration-related problems (e.g., missing env vars)."""


class DependencyUnavailableError(OpenStatisticsError):
    """Raised when an optional dependency is required but not installed."""
