"""
Navigation menu items for NetBox Zabbix Sync Plugin.

For more information on navigation menus, see:
https://docs.netbox.dev/en/stable/plugins/development/navigation/
"""

from netbox.plugins import PluginMenu, PluginMenuButton, PluginMenuItem

plugin_buttons = [
    PluginMenuButton(
        link="plugins:netbox_zabbix_sync_plugin:synchronizationsettings_add",
        title="Add",
        icon_class="mdi mdi-plus-thick",
    )
]

settings_items = (
    PluginMenuItem(
        link="plugins:netbox_zabbix_sync_plugin:synchronizationsettings_list",
        link_text="Synchronization Settings",
        buttons=plugin_buttons,
    ),
)


menu = PluginMenu(
    label="NetBox Zabbix Sync",
    groups=(("Settings", settings_items),),
    icon_class="mdi mdi-sync",
)
