"""
SynchronizationSettings model for NetBox Zabbix Sync Plugin.

For more information on NetBox models, see:
https://docs.netbox.dev/en/stable/plugins/development/models/

For NetBox model features (tags, custom fields, change logging, etc.), see:
https://docs.netbox.dev/en/stable/development/models/#netbox-model-features
"""

from django.db import models
from django.urls import reverse
from netbox.models import NetBoxModel


class SynchronizationSettings(NetBoxModel):
    """
    Model for storing synchronization settings between NetBox and Zabbix.

    This model allows users to configure multiple synchronization profiles with
    optional runner configurations and custom JSON-based settings.
    """

    name = models.CharField(
        max_length=100,
        unique=True,
        help_text="Unique name for this synchronization configuration",
    )
    runner = models.ForeignKey(
        to="netbox_zabbix_sync_plugin.SynchronizationRunner",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="synchronization_settings",
        help_text="Optional synchronization runner for this configuration",
    )
    configuration = models.JSONField(
        default=dict,
        blank=True,
        help_text="JSON configuration for synchronization settings",
    )

    class Meta:
        app_label = "netbox_zabbix_sync_plugin"
        ordering = ("name",)
        verbose_name = "Synchronization Settings"
        verbose_name_plural = "Synchronization Settings"

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self) -> str:
        return reverse(
            "plugins:netbox_zabbix_sync_plugin:synchronizationsettings",
            args=[self.pk],
        )
