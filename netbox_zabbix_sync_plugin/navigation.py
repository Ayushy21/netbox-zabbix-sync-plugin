"""
Navigation menu items for NetBox Zabbix Sync Plugin.

For more information on navigation menus, see:
https://docs.netbox.dev/en/stable/plugins/development/navigation/
"""

from netbox.plugins import PluginMenuButton, PluginMenuItem

plugin_buttons = [
    PluginMenuButton(
        link="plugins:netbox_zabbix_sync_plugin:netboxzabbixsync_add",
        title="Add",
        icon_class="mdi mdi-plus-thick",
    )
]

menu_items = (
    PluginMenuItem(
        link="plugins:netbox_zabbix_sync_plugin:netboxzabbixsync_list",
        link_text="netbox_zabbix_sync",
        buttons=plugin_buttons,
    ),
)
