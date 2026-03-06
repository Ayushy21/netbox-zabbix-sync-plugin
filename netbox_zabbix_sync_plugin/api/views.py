"""
API viewsets for NetBox Zabbix Sync Plugin.

For more information on NetBox REST API viewsets, see:
https://docs.netbox.dev/en/stable/plugins/development/rest-api/#viewsets

For Django REST Framework viewsets, see:
https://www.django-rest-framework.org/api-guide/viewsets/
"""

from netbox.api.viewsets import NetBoxModelViewSet

from ..models import Netbox_Zabbix_Sync
from .serializers import Netbox_Zabbix_SyncSerializer


class Netbox_Zabbix_SyncViewSet(NetBoxModelViewSet):
    queryset = Netbox_Zabbix_Sync.objects.all()
    serializer_class = Netbox_Zabbix_SyncSerializer

