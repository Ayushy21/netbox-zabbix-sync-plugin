"""
Views for synchronization scheduling and execution.
"""

import json
import logging

from dcim.models import Device
from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.generic import View
from virtualization.models import VirtualMachine

from ..forms.synchronization import ScheduleSynchronizationForm
from ..models import SynchronizationRunner
from ..services import WebserverError, get_backend
from .mixins import RunnerPermissionMixin

logger = logging.getLogger(__name__)


class ScheduleSynchronizationView(RunnerPermissionMixin, View):
    """Schedule a synchronization, optionally filtered by device or VM.

    The form only offers runners the user may change and devices/VMs the user may view.
    """

    template_name = "netbox_zabbix_sync_plugin/schedule_synchronization.html"

    def _get_form(self, request, *args, **kwargs) -> ScheduleSynchronizationForm:
        form = ScheduleSynchronizationForm(*args, **kwargs)
        user = request.user
        form.fields["runner"].queryset = SynchronizationRunner.objects.restrict(user, "change")
        form.fields["device"].queryset = Device.objects.restrict(user, "view")
        form.fields["vm"].queryset = VirtualMachine.objects.restrict(user, "view")
        return form

    def _render(self, request, form):
        runners = form.fields["runner"].queryset
        return render(
            request,
            self.template_name,
            {
                "form": form,
                "runner_modes_json": json.dumps({str(r.pk): r.mode for r in runners}),
            },
        )

    def get(self, request):
        form = self._get_form(request, initial=request.GET)
        return self._render(request, form)

    def post(self, request):
        form = self._get_form(request, request.POST)
        if not form.is_valid():
            return self._render(request, form)

        runner = form.cleaned_data["runner"]
        payload = form.get_sync_payload()

        backend = get_backend(runner)
        try:
            result = backend.trigger_sync(payload)
        except RuntimeError as e:
            messages.error(request, str(e))
            return self._render(request, form)
        except WebserverError as e:
            messages.error(request, e.message)
            return self._render(request, form)
        except Exception:
            logger.exception("Unexpected error triggering sync for runner %s", runner.name)
            messages.error(request, "An unexpected error occurred.")
            return self._render(request, form)

        # If the backend returned a sync_log_id (local mode), redirect to the live log view
        sync_log_id = result.get("sync_log_id") if isinstance(result, dict) else None
        if sync_log_id:
            messages.success(request, f"Sync started for runner '{runner.name}'.")
            return redirect("plugins:netbox_zabbix_sync_plugin:sync_log_detail", pk=sync_log_id)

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
