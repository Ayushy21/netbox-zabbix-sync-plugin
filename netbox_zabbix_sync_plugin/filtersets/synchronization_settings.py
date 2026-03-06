"""
Filtersets for SynchronizationSettings model.

For more information on NetBox filtersets, see:
https://docs.netbox.dev/en/stable/plugins/development/filtersets/

For django-filters documentation, see:
https://django-filter.readthedocs.io/
"""

import django_filters
from netbox.filtersets import NetBoxModelFilterSet

from ..models import SynchronizationRunner, SynchronizationSettings


class SynchronizationSettingsFilterSet(NetBoxModelFilterSet):
    """Filterset for SynchronizationSettings model."""

    name = django_filters.CharFilter(field_name="name", lookup_expr="icontains", label="Name")
    runner_id = django_filters.ModelMultipleChoiceFilter(
        queryset=SynchronizationRunner.objects.all(), label="Runner (ID)"
    )
    runner = django_filters.ModelMultipleChoiceFilter(
        field_name="runner__name",
        queryset=SynchronizationRunner.objects.all(),
        to_field_name="name",
        label="Runner (name)",
    )

    class Meta:
        model = SynchronizationSettings
        fields = (
            "id",
            "name",
            "runner",
        )

    def search(self, queryset, name, value):
        """Override search to search across multiple fields."""
        return queryset.filter(name__icontains=value)
