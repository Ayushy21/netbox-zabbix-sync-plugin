"""
API serializers for NetBox Zabbix Sync Plugin.
"""

from .synchronization_runner import SynchronizationRunnerSerializer
from .synchronization_settings import SynchronizationSettingsSerializer

__all__ = (
    "SynchronizationSettingsSerializer",
    "SynchronizationRunnerSerializer",
)
