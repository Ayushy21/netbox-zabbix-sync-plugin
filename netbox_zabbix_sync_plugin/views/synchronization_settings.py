"""
Views for SynchronizationSettings model.

For more information on NetBox views, see:
https://docs.netbox.dev/en/stable/plugins/development/views/

For generic view classes, see:
https://docs.netbox.dev/en/stable/development/views/
"""

from netbox.views import generic

from .. import filtersets, forms, models, tables


class SynchronizationSettingsView(generic.ObjectView):
    """Detail view for a single SynchronizationSettings object."""

    queryset = models.SynchronizationSettings.objects.all()


class SynchronizationSettingsListView(generic.ObjectListView):
    """List view for SynchronizationSettings objects."""

    queryset = models.SynchronizationSettings.objects.all()
    table = tables.SynchronizationSettingsTable
    filterset = filtersets.SynchronizationSettingsFilterSet


class SynchronizationSettingsEditView(generic.ObjectEditView):
    """Create/Edit view for SynchronizationSettings objects."""

    queryset = models.SynchronizationSettings.objects.all()
    form = forms.SynchronizationSettingsForm


class SynchronizationSettingsDeleteView(generic.ObjectDeleteView):
    """Delete view for a single SynchronizationSettings object."""

    queryset = models.SynchronizationSettings.objects.all()


class SynchronizationSettingsBulkImportView(generic.BulkImportView):
    """Bulk import view for SynchronizationSettings objects."""

    queryset = models.SynchronizationSettings.objects.all()
    model_form = forms.SynchronizationSettingsImportForm


class SynchronizationSettingsBulkEditView(generic.BulkEditView):
    """Bulk edit view for SynchronizationSettings objects."""

    queryset = models.SynchronizationSettings.objects.all()
    filterset = filtersets.SynchronizationSettingsFilterSet
    table = tables.SynchronizationSettingsTable
    form = forms.SynchronizationSettingsBulkEditForm


class SynchronizationSettingsBulkDeleteView(generic.BulkDeleteView):
    """Bulk delete view for SynchronizationSettings objects."""

    queryset = models.SynchronizationSettings.objects.all()
    filterset = filtersets.SynchronizationSettingsFilterSet
    table = tables.SynchronizationSettingsTable
