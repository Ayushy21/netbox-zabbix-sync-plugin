"""
API serializers for SynchronizationRunner model.

Serializers are required for NetBox event handling (webhooks, change logging).
They also power the REST API endpoints.

For more information on NetBox REST API serializers, see:
https://docs.netbox.dev/en/stable/plugins/development/rest-api/#serializers

For Django REST Framework serializers, see:
https://www.django-rest-framework.org/api-guide/serializers/
"""

from dcim.api.serializers import DeviceSerializer
from netbox.api.serializers import NetBoxModelSerializer
from rest_framework import serializers

from ...models import SynchronizationRunner


class SynchronizationRunnerSerializer(NetBoxModelSerializer):
    """Serializer for SynchronizationRunner model."""

    url = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_zabbix_sync_plugin-api:synchronizationrunner-detail"
    )
    device = DeviceSerializer(nested=True, required=False, allow_null=True)

    class Meta:
        model = SynchronizationRunner
        fields = (
            "id",
            "url",
            "display",
            "name",
            "description",
            "url",
            "token",
            "device",
            "tags",
            "custom_fields",
            "created",
            "last_updated",
        )
        brief_fields = (
            "id",
            "url",
            "display",
            "name",
        )
