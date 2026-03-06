"""
Navigation menu items for NetBox Zabbix Sync Plugin.

For more information on navigation menus, see:
https://docs.netbox.dev/en/stable/plugins/development/navigation/
"""

from netbox.plugins import PluginMenu, PluginMenuButton, PluginMenuItem

settings_buttons = [
    PluginMenuButton(
        link="plugins:netbox_zabbix_sync_plugin:synchronizationsettings_add",
        title="Add",
        icon_class="mdi mdi-plus-thick",
    )
]

runner_buttons = [
    PluginMenuButton(
        link="plugins:netbox_zabbix_sync_plugin:synchronizationrunner_add",
        title="Add",
        icon_class="mdi mdi-plus-thick",
    )
]

actions_items = (
    PluginMenuItem(
        link="plugins:netbox_zabbix_sync_plugin:schedule_synchronization",
        link_text="Schedule Synchronization",
        permissions=["netbox_zabbix_sync_plugin.view_synchronizationrunner"],
    ),
)

settings_items = (
    PluginMenuItem(
        link="plugins:netbox_zabbix_sync_plugin:synchronizationrunner_list",
        link_text="Synchronization Runners",
        buttons=runner_buttons,
    ),
    PluginMenuItem(
        link="plugins:netbox_zabbix_sync_plugin:synchronizationsettings_list",
        link_text="Synchronization Settings",
        buttons=settings_buttons,
    ),
)


menu = PluginMenu(
    label="NetBox Zabbix Sync",
    groups=(
        ("Actions", actions_items),
        ("Settings", settings_items),
    ),
    icon_class="mdi mdi-sync",
)
