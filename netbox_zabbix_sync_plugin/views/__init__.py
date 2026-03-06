"""
Views for NetBox Zabbix Sync Plugin.
"""

from .synchronization import ScheduleSynchronizationView
from .synchronization_runner import (
    SynchronizationRunnerBulkDeleteView,
    SynchronizationRunnerBulkEditView,
    SynchronizationRunnerBulkImportView,
    SynchronizationRunnerDeleteView,
    SynchronizationRunnerEditView,
    SynchronizationRunnerListView,
    SynchronizationRunnerView,
)
from .synchronization_settings import (
    SynchronizationSettingsBulkDeleteView,
    SynchronizationSettingsBulkEditView,
    SynchronizationSettingsBulkImportView,
    SynchronizationSettingsDeleteView,
    SynchronizationSettingsEditView,
    SynchronizationSettingsListView,
    SynchronizationSettingsView,
)

__all__ = (
    "ScheduleSynchronizationView",
    "SynchronizationSettingsView",
    "SynchronizationSettingsListView",
    "SynchronizationSettingsEditView",
    "SynchronizationSettingsDeleteView",
    "SynchronizationSettingsBulkImportView",
    "SynchronizationSettingsBulkEditView",
    "SynchronizationSettingsBulkDeleteView",
    "SynchronizationRunnerView",
    "SynchronizationRunnerListView",
    "SynchronizationRunnerEditView",
    "SynchronizationRunnerDeleteView",
    "SynchronizationRunnerBulkImportView",
    "SynchronizationRunnerBulkEditView",
    "SynchronizationRunnerBulkDeleteView",
)
