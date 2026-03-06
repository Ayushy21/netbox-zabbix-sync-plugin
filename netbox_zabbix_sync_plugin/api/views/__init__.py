"""
API viewsets for NetBox Zabbix Sync Plugin.
"""

from .synchronization_runner import SynchronizationRunnerViewSet
from .synchronization_settings import SynchronizationSettingsViewSet

__all__ = (
    "SynchronizationSettingsViewSet",
    "SynchronizationRunnerViewSet",
)
