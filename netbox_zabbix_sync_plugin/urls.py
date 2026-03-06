"""
URL patterns for NetBox Zabbix Sync Plugin.

For more information on URL routing, see:
https://docs.netbox.dev/en/stable/plugins/development/views/#url-registration

For Django URL patterns, see:
https://docs.djangoproject.com/en/stable/topics/http/urls/
"""

from django.urls import path
from netbox.views.generic import ObjectChangeLogView

from . import models, views

urlpatterns = (
    # List view
    path(
        "synchronization-settings/",
        views.SynchronizationSettingsListView.as_view(),
        name="synchronizationsettings_list",
    ),
    # Add view
    path(
        "synchronization-settings/add/",
        views.SynchronizationSettingsEditView.as_view(),
        name="synchronizationsettings_add",
    ),
    # Bulk import view
    path(
        "synchronization-settings/import/",
        views.SynchronizationSettingsBulkImportView.as_view(),
        name="synchronizationsettings_import",
    ),
    # Bulk edit view
    path(
        "synchronization-settings/edit/",
        views.SynchronizationSettingsBulkEditView.as_view(),
        name="synchronizationsettings_bulk_edit",
    ),
    # Bulk delete view
    path(
        "synchronization-settings/delete/",
        views.SynchronizationSettingsBulkDeleteView.as_view(),
        name="synchronizationsettings_bulk_delete",
    ),
    # Detail view
    path(
        "synchronization-settings/<int:pk>/",
        views.SynchronizationSettingsView.as_view(),
        name="synchronizationsettings",
    ),
    # Edit view
    path(
        "synchronization-settings/<int:pk>/edit/",
        views.SynchronizationSettingsEditView.as_view(),
        name="synchronizationsettings_edit",
    ),
    # Delete view
    path(
        "synchronization-settings/<int:pk>/delete/",
        views.SynchronizationSettingsDeleteView.as_view(),
        name="synchronizationsettings_delete",
    ),
    # Changelog view
    path(
        "synchronization-settings/<int:pk>/changelog/",
        ObjectChangeLogView.as_view(),
        name="synchronizationsettings_changelog",
        kwargs={"model": models.SynchronizationSettings},
    ),
)
