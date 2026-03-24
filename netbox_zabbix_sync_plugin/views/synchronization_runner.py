"""
Views for SynchronizationRunner model.

For more information on NetBox views, see:
https://docs.netbox.dev/en/stable/plugins/development/views/

For generic view classes, see:
https://docs.netbox.dev/en/stable/development/views/
"""

from netbox.views import generic

from .. import filtersets, forms, models, tables


class SynchronizationRunnerView(generic.ObjectView):
    """Detail view for a single SynchronizationRunner object."""

    queryset = models.SynchronizationRunner.objects.all()

    def get_extra_context(self, request, instance):
        from core.choices import JobIntervalChoices, JobStatusChoices

        from ..jobs import SyncJob

        job = (
            SyncJob.get_jobs(instance=instance)
            .filter(status__in=JobStatusChoices.ENQUEUED_STATE_CHOICES)
            .first()
        )
        interval_labels = dict(JobIntervalChoices.CHOICES)
        return {
            "scheduled_job": job,
            "schedule_interval_label": interval_labels.get(job.interval) if job and job.interval else None,
        }


class SynchronizationRunnerListView(generic.ObjectListView):
    """List view for SynchronizationRunner objects."""

    queryset = models.SynchronizationRunner.objects.all()
    table = tables.SynchronizationRunnerTable
    filterset = filtersets.SynchronizationRunnerFilterSet
    filterset_form = forms.SynchronizationRunnerFilterForm


class SynchronizationRunnerEditView(generic.ObjectEditView):
    """Create/Edit view for SynchronizationRunner objects."""

    queryset = models.SynchronizationRunner.objects.all()
    form = forms.SynchronizationRunnerForm


class SynchronizationRunnerDeleteView(generic.ObjectDeleteView):
    """Delete view for a single SynchronizationRunner object."""

    queryset = models.SynchronizationRunner.objects.all()


class SynchronizationRunnerBulkImportView(generic.BulkImportView):
    """Bulk import view for SynchronizationRunner objects."""

    queryset = models.SynchronizationRunner.objects.all()
    model_form = forms.SynchronizationRunnerImportForm


class SynchronizationRunnerBulkEditView(generic.BulkEditView):
    """Bulk edit view for SynchronizationRunner objects."""

    queryset = models.SynchronizationRunner.objects.all()
    filterset = filtersets.SynchronizationRunnerFilterSet
    table = tables.SynchronizationRunnerTable
    form = forms.SynchronizationRunnerBulkEditForm


class SynchronizationRunnerBulkDeleteView(generic.BulkDeleteView):
    """Bulk delete view for SynchronizationRunner objects."""

    queryset = models.SynchronizationRunner.objects.all()
    filterset = filtersets.SynchronizationRunnerFilterSet
    table = tables.SynchronizationRunnerTable
