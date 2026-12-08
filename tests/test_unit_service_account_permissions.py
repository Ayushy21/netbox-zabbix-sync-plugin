"""Unit tests for the NetBox object types granted to the service account."""

import ast
from pathlib import Path

_SERVICE_ACCOUNT = Path(__file__).parent.parent / "netbox_zabbix_sync_plugin" / "services" / "service_account.py"


def _read_object_types() -> set[tuple[str, str]]:
    """Parse ``_READ_OBJECT_TYPES`` without importing NetBox-dependent modules."""
    tree = ast.parse(_SERVICE_ACCOUNT.read_text())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "_READ_OBJECT_TYPES" for t in node.targets
        ):
            return set(ast.literal_eval(node.value))
    raise AssertionError("_READ_OBJECT_TYPES not found")


def test_read_permissions_include_every_endpoint_fetched_unconditionally_by_sync():
    # netbox-zabbix-sync 4.2.0 Sync.start() lists these on every run.
    required = {
        ("dcim", "device"),
        ("dcim", "devicerole"),
        ("dcim", "region"),
        ("dcim", "sitegroup"),
        ("extras", "customfield"),
    }
    assert required - _read_object_types() == set()
