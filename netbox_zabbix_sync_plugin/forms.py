"""
Forms for NetBox Zabbix Sync Plugin.

For more information on NetBox forms, see:
https://docs.netbox.dev/en/stable/plugins/development/forms/
"""

from netbox.forms import NetBoxModelForm

from .models import Netbox_Zabbix_Sync


class Netbox_Zabbix_SyncForm(NetBoxModelForm):
    class Meta:
        model = Netbox_Zabbix_Sync
        fields = ("name", "tags")
