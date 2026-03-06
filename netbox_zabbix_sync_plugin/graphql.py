"""
GraphQL schema for NetBox Zabbix Sync Plugin.

For more information on NetBox GraphQL, see:
https://docs.netbox.dev/en/stable/plugins/development/graphql/

For Strawberry GraphQL documentation, see:
https://strawberry.rocks/
"""

import strawberry
import strawberry_django

from .models import SynchronizationRunner, SynchronizationSettings


@strawberry_django.type(
    SynchronizationSettings,
    fields="__all__",
)
class SynchronizationSettingsType:
    """GraphQL type for SynchronizationSettings model."""

    pass


@strawberry_django.type(
    SynchronizationRunner,
    fields="__all__",
)
class SynchronizationRunnerType:
    """GraphQL type for SynchronizationRunner model."""

    pass


@strawberry.type(name="Query")
class NetBoxZabbixSyncQuery:
    """GraphQL queries for NetBox Zabbix Sync Plugin."""

    synchronizationsettings: SynchronizationSettingsType = strawberry_django.field()
    synchronizationsettings_list: list[SynchronizationSettingsType] = strawberry_django.field()
    synchronizationrunner: SynchronizationRunnerType = strawberry_django.field()
    synchronizationrunner_list: list[SynchronizationRunnerType] = strawberry_django.field()


schema = [
    NetBoxZabbixSyncQuery,
]
