"""
Filtersets for SynchronizationSettings model.

For more information on NetBox filtersets, see:
https://docs.netbox.dev/en/stable/plugins/development/filtersets/

For django-filters documentation, see:
https://django-filter.readthedocs.io/
"""

import django_filters
from netbox.filtersets import NetBoxModelFilterSet

from ..models import SynchronizationSettings


class SynchronizationSettingsFilterSet(NetBoxModelFilterSet):
    """Filterset for SynchronizationSettings model."""

    name = django_filters.CharFilter(
        field_name="name",
        lookup_expr="icontains",
        label="Name"
    )
    remote_runner_url = django_filters.CharFilter(
        field_name="remote_runner_url",
        lookup_expr="icontains",
        label="Remote Runner URL"
    )

    class Meta:
        model = SynchronizationSettings
        fields = (
            "id",
            "name",
            "remote_runner_url",
            "remote_runner_token",
        )

    def search(self, queryset, name, value):
        """Override search to search across multiple fields."""
        return queryset.filter(
            name__icontains=value
        )
