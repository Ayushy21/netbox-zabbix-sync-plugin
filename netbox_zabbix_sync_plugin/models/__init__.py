"""
Models for NetBox Zabbix Sync Plugin.
"""

from .synchronization_runner import SynchronizationRunner
from .synchronization_settings import SynchronizationSettings

__all__ = (
    "SynchronizationSettings",
    "SynchronizationRunner",
)
