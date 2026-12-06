# Compatibility

This document tracks the minimum and maximum supported NetBox versions for each release of NetBox Zabbix Sync Plugin.

| Plugin Version | Minimum NetBox Version | Maximum NetBox Version |
|----------------|------------------------|------------------------|
| 0.5.0+ | 4.5.0 | 4.7.99 |
| 0.1.0 | 4.5.0 | 4.5.99 |

## Zabbix compatibility

Zabbix support is provided by the bundled `netbox-zabbix-sync` library.

| Plugin Version | netbox-zabbix-sync | Zabbix versions |
|----------------|--------------------|-----------------|
| 0.6.0+ | 4.2.0 | 8.0, plus the versions supported by netbox-zabbix-sync 4.2.0 |
| 0.5.0 - 0.5.2 | 4.0.1 | see netbox-zabbix-sync 4.0.1 |

## Known issues

- **NetBox 4.7.0 and later: new devices are not synced to Zabbix.** NetBox 4.7 returns selection custom fields in a new format that pynetbox, and therefore the netbox-zabbix-sync library, cannot write back yet. Creating a new host in Zabbix fails, and hostgroup formats that use selection custom fields stop resolving. This affects local runners, and remote runners whose webserver syncs a NetBox 4.7 instance. The plugin itself works on NetBox 4.7; the fix has to come from pynetbox and the library. Follow [netbox-zabbix-sync#231](https://github.com/TheNetworkGuy/netbox-zabbix-sync/issues/231) for the status.

## Notes

- This plugin requires Python 3.12 or later
- NetBox 4.6 upgraded its underlying framework to Django 6.0 (from 5.1) and now requires PostgreSQL 15+ and Redis 6.0+; make sure your NetBox host meets those requirements before upgrading past 4.5
- Always test your plugin with the target NetBox version before upgrading in production
- Check the [NetBox release notes](https://docs.netbox.dev/en/stable/release-notes/) for breaking changes

## Upgrading

When upgrading NetBox or this plugin:

1. Review the NetBox release notes for any breaking changes
2. Test the upgrade in a development environment
3. Backup your database before upgrading production
4. Run database migrations: `python manage.py migrate`
5. Clear the cache: `python manage.py clearcache`
