"""
Tables for SynchronizationSettings model.

For more information on NetBox tables, see:
https://docs.netbox.dev/en/stable/plugins/development/tables/

For django-tables2 documentation, see:
https://django-tables2.readthedocs.io/
"""

import django_tables2 as tables
from netbox.tables import NetBoxTable
from netbox.tables.columns import TagColumn

from ..models import SynchronizationSettings


class SynchronizationSettingsTable(NetBoxTable):
    """Table for displaying SynchronizationSettings objects in list views."""

    name = tables.Column(linkify=True)
    remote_runner_url = tables.Column(verbose_name="Remote Runner URL")
    configuration = tables.columns.JSONColumn(verbose_name="Configuration")
    tags = TagColumn(url_name="plugins:netbox_zabbix_sync_plugin:synchronizationsettings_list")

    class Meta(NetBoxTable.Meta):
        model = SynchronizationSettings
        fields = (
            "pk",
            "id",
            "name",
            "remote_runner_url",
            "remote_runner_token",
            "configuration",
            "tags",
            "created",
            "last_updated",
            "actions",
        )
        default_columns = (
            "name",
            "remote_runner_url",
        )
