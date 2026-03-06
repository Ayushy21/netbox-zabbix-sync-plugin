"""
GraphQL schema for NetBox Zabbix Sync Plugin.

For more information on NetBox GraphQL, see:
https://docs.netbox.dev/en/stable/plugins/development/graphql/

For Strawberry GraphQL documentation, see:
https://strawberry.rocks/
"""

from typing import List

import strawberry
import strawberry_django

from .models import Netbox_Zabbix_Sync


@strawberry_django.type(
    Netbox_Zabbix_Sync,
    fields='__all__',
)
class Netbox_Zabbix_SyncType:
    """GraphQL type for Netbox_Zabbix_Sync model."""
    pass


@strawberry.type(name="Query")
class Netbox_Zabbix_SyncQuery:
    """GraphQL queries for NetBox Zabbix Sync Plugin."""

    netboxzabbixsync: Netbox_Zabbix_SyncType = strawberry_django.field()
    netboxzabbixsync_list: List[Netbox_Zabbix_SyncType] = strawberry_django.field()


schema = [
    Netbox_Zabbix_SyncQuery,
]

