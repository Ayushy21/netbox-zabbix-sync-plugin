"""
Filtersets for NetBox Zabbix Sync Plugin.

For more information on NetBox filtersets, see:
https://docs.netbox.dev/en/stable/plugins/development/filtersets/

For django-filters documentation, see:
https://django-filter.readthedocs.io/
"""

from netbox.filtersets import NetBoxModelFilterSet

from .models import Netbox_Zabbix_Sync


class Netbox_Zabbix_SyncFilterSet(NetBoxModelFilterSet):
    class Meta:
        model = Netbox_Zabbix_Sync
        fields = ("id", "name")

    def search(self, queryset, name, value):
        return queryset.filter(name__icontains=value)
