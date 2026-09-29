"""
Zabbix tab views for Device and VirtualMachine detail pages.

Registers as additional tabs on the core Device and VM views using
NetBox's register_model_view() mechanism.

Note: the property tests in ``tests/`` load this module with stubbed Django/NetBox
modules, so keep its imports limited to the stubbed ones (the AJAX endpoint lives
in ``zabbix_tab_fetch.py`` for that reason).
"""

import logging

from dcim.models import Device
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from netbox.views import generic
from utilities.views import ViewTab, register_model_view
from virtualization.models import VirtualMachine

from ..models import SynchronizationRunner
from ..services.config_cache import get_device_cf
from ..services.zabbix_client import get_host_maintenance, get_host_problems, get_zabbix_base_url

logger = logging.getLogger(__name__)

RUNNER_VIEW_PERMISSION = "netbox_zabbix_sync_plugin.view_synchronizationrunner"
TEMPLATE_NAME = "netbox_zabbix_sync_plugin/zabbix_tab.html"


def _has_primary_ip(obj) -> bool:
    """Return True if the object has any primary IP (v4 or v6)."""
    return bool(getattr(obj, "primary_ip4", None) or getattr(obj, "primary_ip6", None))


def _get_zabbix_hostid(obj):
    """Return the Zabbix host ID custom field value, or None.

    The custom field name is read from the config cache (populated at
    startup and updated when sync config is saved via the GUI).
    """
    try:
        return obj.cf.get(get_device_cf())
    except Exception:
        return None


def _tab_visible(obj, preferred_runner) -> bool:
    """Tab is visible when a preferred runner exists and the object has a primary IP."""
    return preferred_runner is not None and _has_primary_ip(obj)


def _visible_runners(user):
    """Return ``(runners, preferred_runner)`` limited to the runners the user may view.

    The preferred runner is used when the user may view it; otherwise the
    first runner the user may view is used instead.
    """
    runners = SynchronizationRunner.objects.restrict(user, "view")
    preferred = SynchronizationRunner.get_preferred()
    if preferred is None or not runners.filter(pk=preferred.pk).exists():
        preferred = runners.first()
    return runners, preferred


def add_problem_links(problems, zabbix_base_url):
    """Add a Zabbix deep-link URL to each problem (``None`` when it cannot be built)."""
    for p in problems:
        if zabbix_base_url and p.get("triggerid") and p.get("eventid"):
            p["link"] = f"{zabbix_base_url}/tr_events.php?triggerid={p['triggerid']}&eventid={p['eventid']}"
        else:
            p["link"] = None


def _build_zabbix_context(obj, object_type, preferred_runner, runners):
    """Build the Zabbix tab context dict for a device or VM.

    Fetches maintenance and problems using the preferred runner, resolves
    the Zabbix base URL, enriches problems with deep-link URLs, and adds
    runner selector context. ``runners`` must already be limited to the
    runners the user may view.
    """
    hostid = _get_zabbix_hostid(obj)
    sync_url = reverse("plugins:netbox_zabbix_sync_plugin:schedule_synchronization")

    ctx = {
        "object": obj,
        "object_type": object_type,
        "tab_hidden": False,
        "zabbix_hostid": hostid,
        "sync_url": sync_url,
        "maintenance": None,
        "problems": None,
        "runners": runners,
        "preferred_runner": preferred_runner,
        "zabbix_base_url": None,
    }

    zabbix_base_url = get_zabbix_base_url(preferred_runner)
    ctx["zabbix_base_url"] = zabbix_base_url

    if hostid:
        ctx["maintenance"] = get_host_maintenance(str(hostid), preferred_runner)
        problems_data = get_host_problems(str(hostid), preferred_runner)
        add_problem_links(problems_data.get("problems", []), zabbix_base_url)
        ctx["problems"] = problems_data

    return ctx


class ZabbixTabView(generic.ObjectView):
    """Shared implementation of the Zabbix tab for devices and VMs."""

    object_type: str
    no_ip_reason: str

    def _hidden(self, request, obj, reason):
        return render(
            request,
            TEMPLATE_NAME,
            {"object": obj, "tab": self.tab, "tab_hidden": True, "tab_hidden_reason": reason},
        )

    def get(self, request, pk):
        # self.queryset has been restricted to the objects the user may view by ObjectView
        obj = get_object_or_404(self.queryset, pk=pk)

        if not request.user.has_perm(RUNNER_VIEW_PERMISSION):
            return self._hidden(request, obj, "You do not have permission to view synchronization runners.")

        runners, preferred_runner = _visible_runners(request.user)
        if not _tab_visible(obj, preferred_runner):
            reason = "No runner is configured." if preferred_runner is None else self.no_ip_reason
            return self._hidden(request, obj, reason)

        ctx = _build_zabbix_context(obj, self.object_type, preferred_runner, runners)
        ctx["tab"] = self.tab
        return render(request, TEMPLATE_NAME, ctx)


@register_model_view(Device, name="zabbix", path="zabbix")
class DeviceZabbixTabView(ZabbixTabView):
    """Zabbix tab on Device detail page."""

    queryset = Device.objects.all()
    tab = ViewTab(label="Zabbix", hide_if_empty=False)
    object_type = "device"
    no_ip_reason = "This device has no primary IP address."


@register_model_view(VirtualMachine, name="zabbix", path="zabbix")
class VMZabbixTabView(ZabbixTabView):
    """Zabbix tab on VirtualMachine detail page."""

    queryset = VirtualMachine.objects.all()
    tab = ViewTab(label="Zabbix", hide_if_empty=False)
    object_type = "vm"
    no_ip_reason = "This virtual machine has no primary IP address."
