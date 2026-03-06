"""
API viewsets for SynchronizationSettings model.

For more information on NetBox REST API viewsets, see:
https://docs.netbox.dev/en/stable/plugins/development/rest-api/#viewsets

For Django REST Framework viewsets, see:
https://www.django-rest-framework.org/api-guide/viewsets/
"""

from netbox.api.viewsets import NetBoxModelViewSet

from ...models import SynchronizationSettings
from ..serializers import SynchronizationSettingsSerializer


class SynchronizationSettingsViewSet(NetBoxModelViewSet):
    """API viewset for SynchronizationSettings model."""

    queryset = SynchronizationSettings.objects.all()
    serializer_class = SynchronizationSettingsSerializer
