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
    # Synchronization - Schedule view
    path(
        "schedule-synchronization/",
        views.ScheduleSynchronizationView.as_view(),
        name="schedule_synchronization",
    ),
    # SynchronizationSettings - List view
    path(
        "synchronization-settings/",
        views.SynchronizationSettingsListView.as_view(),
        name="synchronizationsettings_list",
    ),
    # SynchronizationSettings - Add view
    path(
        "synchronization-settings/add/",
        views.SynchronizationSettingsEditView.as_view(),
        name="synchronizationsettings_add",
    ),
    # SynchronizationSettings - Bulk import view
    path(
        "synchronization-settings/import/",
        views.SynchronizationSettingsBulkImportView.as_view(),
        name="synchronizationsettings_import",
    ),
    # SynchronizationSettings - Bulk edit view
    path(
        "synchronization-settings/edit/",
        views.SynchronizationSettingsBulkEditView.as_view(),
        name="synchronizationsettings_bulk_edit",
    ),
    # SynchronizationSettings - Bulk delete view
    path(
        "synchronization-settings/delete/",
        views.SynchronizationSettingsBulkDeleteView.as_view(),
        name="synchronizationsettings_bulk_delete",
    ),
    # SynchronizationSettings - Detail view
    path(
        "synchronization-settings/<int:pk>/",
        views.SynchronizationSettingsView.as_view(),
        name="synchronizationsettings",
    ),
    # SynchronizationSettings - Edit view
    path(
        "synchronization-settings/<int:pk>/edit/",
        views.SynchronizationSettingsEditView.as_view(),
        name="synchronizationsettings_edit",
    ),
    # SynchronizationSettings - Delete view
    path(
        "synchronization-settings/<int:pk>/delete/",
        views.SynchronizationSettingsDeleteView.as_view(),
        name="synchronizationsettings_delete",
    ),
    # SynchronizationSettings - Changelog view
    path(
        "synchronization-settings/<int:pk>/changelog/",
        ObjectChangeLogView.as_view(),
        name="synchronizationsettings_changelog",
        kwargs={"model": models.SynchronizationSettings},
    ),
    # SynchronizationRunner - List view
    path(
        "synchronization-runners/",
        views.SynchronizationRunnerListView.as_view(),
        name="synchronizationrunner_list",
    ),
    # SynchronizationRunner - Add view
    path(
        "synchronization-runners/add/",
        views.SynchronizationRunnerEditView.as_view(),
        name="synchronizationrunner_add",
    ),
    # SynchronizationRunner - Bulk import view
    path(
        "synchronization-runners/import/",
        views.SynchronizationRunnerBulkImportView.as_view(),
        name="synchronizationrunner_import",
    ),
    # SynchronizationRunner - Bulk edit view
    path(
        "synchronization-runners/edit/",
        views.SynchronizationRunnerBulkEditView.as_view(),
        name="synchronizationrunner_bulk_edit",
    ),
    # SynchronizationRunner - Bulk delete view
    path(
        "synchronization-runners/delete/",
        views.SynchronizationRunnerBulkDeleteView.as_view(),
        name="synchronizationrunner_bulk_delete",
    ),
    # SynchronizationRunner - Detail view
    path(
        "synchronization-runners/<int:pk>/",
        views.SynchronizationRunnerView.as_view(),
        name="synchronizationrunner",
    ),
    # SynchronizationRunner - Edit view
    path(
        "synchronization-runners/<int:pk>/edit/",
        views.SynchronizationRunnerEditView.as_view(),
        name="synchronizationrunner_edit",
    ),
    # SynchronizationRunner - Delete view
    path(
        "synchronization-runners/<int:pk>/delete/",
        views.SynchronizationRunnerDeleteView.as_view(),
        name="synchronizationrunner_delete",
    ),
    # SynchronizationRunner - Changelog view
    path(
        "synchronization-runners/<int:pk>/changelog/",
        ObjectChangeLogView.as_view(),
        name="synchronizationrunner_changelog",
        kwargs={"model": models.SynchronizationRunner},
    ),
)
