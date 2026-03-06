"""
Views for NetBox Zabbix Sync Plugin.

For more information on NetBox views, see:
https://docs.netbox.dev/en/stable/plugins/development/views/

For generic view classes, see:
https://docs.netbox.dev/en/stable/development/views/
"""

from netbox.views import generic

from . import filtersets, forms, models, tables


class Netbox_Zabbix_SyncView(generic.ObjectView):
    queryset = models.Netbox_Zabbix_Sync.objects.all()


class Netbox_Zabbix_SyncListView(generic.ObjectListView):
    queryset = models.Netbox_Zabbix_Sync.objects.all()
    table = tables.Netbox_Zabbix_SyncTable
    filterset = filtersets.Netbox_Zabbix_SyncFilterSet


class Netbox_Zabbix_SyncEditView(generic.ObjectEditView):
    queryset = models.Netbox_Zabbix_Sync.objects.all()
    form = forms.Netbox_Zabbix_SyncForm


class Netbox_Zabbix_SyncDeleteView(generic.ObjectDeleteView):
    queryset = models.Netbox_Zabbix_Sync.objects.all()
