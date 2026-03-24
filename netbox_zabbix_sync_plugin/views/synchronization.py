"""
Views for synchronization scheduling and execution.
"""

import logging

from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.generic import View

from ..forms.synchronization import ScheduleSynchronizationForm
from ..services import WebserverError
from ..services.hmac_client import HMACClient

logger = logging.getLogger(__name__)


class ScheduleSynchronizationView(View):
    """Schedule a synchronization, optionally filtered by device or VM."""

    def get(self, request):
        form = ScheduleSynchronizationForm(initial=request.GET)
        return render(request, "netbox_zabbix_sync_plugin/schedule_synchronization.html", {"form": form})

    def post(self, request):
        form = ScheduleSynchronizationForm(request.POST)
        if not form.is_valid():
            return render(request, "netbox_zabbix_sync_plugin/schedule_synchronization.html", {"form": form})

        runner = form.cleaned_data["runner"]
        payload = form.get_sync_payload()

        client = HMACClient(runner.url, runner.token)
        try:
            client.post("/sync", payload)
        except WebserverError as e:
            messages.error(request, e.message)
            return render(request, "netbox_zabbix_sync_plugin/schedule_synchronization.html", {"form": form})
        except Exception:
            logger.exception("Unexpected error triggering sync for runner %s", runner.name)
            messages.error(request, "An unexpected error occurred.")
            return render(request, "netbox_zabbix_sync_plugin/schedule_synchronization.html", {"form": form})

        device = form.cleaned_data.get("device")
        vm = form.cleaned_data.get("vm")
        if device:
            messages.success(request, f"Sync triggered for device '{device.name}' via runner '{runner.name}'.")
            return redirect(device.get_absolute_url())
        elif vm:
            messages.success(request, f"Sync triggered for VM '{vm.name}' via runner '{runner.name}'.")
            return redirect(vm.get_absolute_url())
        else:
            messages.success(request, f"Full sync triggered via runner '{runner.name}'.")
            return redirect(runner.get_absolute_url())
