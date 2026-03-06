"""
API serializers for SynchronizationSettings model.

Serializers are required for NetBox event handling (webhooks, change logging).
They also power the REST API endpoints.

For more information on NetBox REST API serializers, see:
https://docs.netbox.dev/en/stable/plugins/development/rest-api/#serializers

For Django REST Framework serializers, see:
https://www.django-rest-framework.org/api-guide/serializers/
"""

from netbox.api.serializers import NetBoxModelSerializer
from rest_framework import serializers

from ...models import SynchronizationSettings


class SynchronizationSettingsSerializer(NetBoxModelSerializer):
    """Serializer for SynchronizationSettings model."""

    url = serializers.HyperlinkedIdentityField(
        view_name="plugins-api:netbox_zabbix_sync_plugin-api:synchronizationsettings-detail"
    )
    runner = serializers.SerializerMethodField(read_only=True)
    configuration = serializers.JSONField(required=False, allow_null=True)

    class Meta:
        model = SynchronizationSettings
        fields = (
            "id",
            "url",
            "display",
            "name",
            "runner",
            "configuration",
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

    def get_runner(self, obj):
        """Return nested runner information."""
        if obj.runner:
            return {
                "id": obj.runner.id,
                "url": self.context["request"].build_absolute_uri(obj.runner.get_absolute_url()),
                "display": str(obj.runner),
                "name": obj.runner.name,
            }
        return None
