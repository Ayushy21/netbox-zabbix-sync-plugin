"""
URL patterns for NetBox Zabbix Sync Plugin.

For more information on URL routing, see:
https://docs.netbox.dev/en/stable/plugins/development/views/#url-registration

For Django URL patterns, see:
https://docs.djangoproject.com/en/stable/topics/http/urls/
"""

from django.urls import path
from netbox.views.generic import ObjectChangeLogView

from . import models, views

urlpatterns = (
    path("netbox-zabbix-syncs/", views.Netbox_Zabbix_SyncListView.as_view(), name="netboxzabbixsync_list"),
    path("netbox-zabbix-syncs/add/", views.Netbox_Zabbix_SyncEditView.as_view(), name="netboxzabbixsync_add"),
    path("netbox-zabbix-syncs/<int:pk>/", views.Netbox_Zabbix_SyncView.as_view(), name="netboxzabbixsync"),
    path("netbox-zabbix-syncs/<int:pk>/edit/", views.Netbox_Zabbix_SyncEditView.as_view(), name="netboxzabbixsync_edit"),
    path("netbox-zabbix-syncs/<int:pk>/delete/", views.Netbox_Zabbix_SyncDeleteView.as_view(), name="netboxzabbixsync_delete"),
    path(
        "netbox-zabbix-syncs/<int:pk>/changelog/",
        ObjectChangeLogView.as_view(),
        name="netboxzabbixsync_changelog",
        kwargs={"model": models.Netbox_Zabbix_Sync},
    ),
)
