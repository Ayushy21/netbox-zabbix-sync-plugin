"""
Views for NetBox Zabbix Sync Plugin.
"""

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
    "SynchronizationSettingsView",
    "SynchronizationSettingsListView",
    "SynchronizationSettingsEditView",
    "SynchronizationSettingsDeleteView",
    "SynchronizationSettingsBulkImportView",
    "SynchronizationSettingsBulkEditView",
    "SynchronizationSettingsBulkDeleteView",
)
