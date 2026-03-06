"""
Tables for NetBox Zabbix Sync Plugin.
"""

from .synchronization_runner import SynchronizationRunnerTable
from .synchronization_settings import SynchronizationSettingsTable

__all__ = (
    "SynchronizationSettingsTable",
    "SynchronizationRunnerTable",
)
