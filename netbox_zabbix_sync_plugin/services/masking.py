"""Utility functions for masking sensitive field values."""

# Fields that should be masked in display
SENSITIVE_FIELDS = {"netbox_token", "zabbix_password", "zabbix_token"}


def mask_value(value: str) -> str:
    """Mask a sensitive value, showing only the last 4 characters."""
    if not value:
        return ""
    if len(value) <= 4:
        return "****"
    return "*" * (len(value) - 4) + value[-4:]
