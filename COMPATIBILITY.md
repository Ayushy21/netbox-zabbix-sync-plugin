# Compatibility

This document tracks the minimum and maximum supported NetBox versions for each release of NetBox Zabbix Sync Plugin.

| Plugin Version | Minimum NetBox Version | Maximum NetBox Version |
|----------------|------------------------|------------------------|
| 0.5.0 | 4.5.0 | 4.7.99 |
| 0.1.0 | 4.5.0 | 4.5.99 |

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
