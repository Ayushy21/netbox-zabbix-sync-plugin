"""
SynchronizationRunner model for NetBox Zabbix Sync Plugin.

For more information on NetBox models, see:
https://docs.netbox.dev/en/stable/plugins/development/models/

For NetBox model features (tags, custom fields, change logging, etc.), see:
https://docs.netbox.dev/en/stable/development/models/#netbox-model-features
"""

from django.db import models
from django.urls import reverse
from netbox.models import NetBoxModel


class SynchronizationRunner(NetBoxModel):
    """
    Model for storing synchronization runner configurations.

    This model represents a runner service that can execute synchronization tasks
    between NetBox and external monitoring systems like Zabbix. Each runner has
    authentication credentials and can optionally be associated with a specific device.
    """

    name = models.CharField(max_length=100, unique=True, help_text="Unique name for this synchronization runner")
    description = models.CharField(max_length=200, blank=True, help_text="Optional description of the runner")
    url = models.URLField(
        max_length=200,
        blank=True,
        help_text="URL endpoint for the runner service (leave blank for local runner)",
    )
    token = models.CharField(
        max_length=255,
        blank=True,
        help_text="Authentication token for the runner service (leave blank for local runner)",
    )
    device = models.ForeignKey(
        to="dcim.Device",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="synchronization_runners",
        help_text="Optional device binding for this runner",
    )

    class Meta:
        app_label = "netbox_zabbix_sync_plugin"
        ordering = ("name",)
        verbose_name = "Synchronization Runner"
        verbose_name_plural = "Synchronization Runners"

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self) -> str:
        return reverse("plugins:netbox_zabbix_sync_plugin:synchronizationrunner", args=[self.pk])
