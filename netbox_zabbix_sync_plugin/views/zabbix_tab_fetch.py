"""
AJAX endpoint used by the Zabbix tab to fetch data for another runner.

It takes a device or VM rather than a Zabbix host ID, so data can only be
fetched for objects the user may view.
"""

from dcim.models import Device
from django.http import Http404, JsonResponse
from django.views.generic import View
from virtualization.models import VirtualMachine

from ..services.zabbix_client import get_host_maintenance, get_host_problems, get_zabbix_base_url
from .mixins import RunnerPermissionMixin, restrict_object
from .zabbix_tab import _get_zabbix_hostid, add_problem_links

OBJECT_MODELS = {
    "device": Device,
    "vm": VirtualMachine,
}


class ZabbixTabFetchView(RunnerPermissionMixin, View):
    """GET ?runner_pk=&object_type=device|vm&object_pk= → Zabbix data as JSON."""

    json_errors = True

    def get(self, request):
        runner_pk = request.GET.get("runner_pk")
        object_type = request.GET.get("object_type")
        object_pk = request.GET.get("object_pk")

        model = OBJECT_MODELS.get(object_type or "")
        if not runner_pk or not object_pk or model is None:
            return JsonResponse({"error": "Missing or invalid runner_pk, object_type or object_pk"}, status=400)

        try:
            runner = self.get_runner(runner_pk)
        except (Http404, ValueError):
            return JsonResponse({"error": "Runner not found"}, status=404)

        try:
            obj = restrict_object(model, request.user, object_pk)
        except (Http404, ValueError):
            return JsonResponse({"error": "Object not found"}, status=404)

        hostid = _get_zabbix_hostid(obj)
        if not hostid:
            return JsonResponse({"error": "This object is not linked to a Zabbix host"}, status=404)

        maintenance = get_host_maintenance(str(hostid), runner)
        problems_data = get_host_problems(str(hostid), runner)

        # Resolve base URL for deep links
        base_url = get_zabbix_base_url(runner)
        add_problem_links(problems_data.get("problems", []), base_url)
        for p in problems_data.get("problems", []):
            # Convert datetime to ISO string for JSON serialization
            if p.get("timestamp"):
                p["timestamp"] = p["timestamp"].isoformat()

        # Convert maintenance_until datetime to ISO string
        if maintenance.get("maintenance_until"):
            maintenance["maintenance_until"] = maintenance["maintenance_until"].isoformat()

        return JsonResponse(
            {
                "runner_name": runner.name,
                "zabbix_base_url": base_url,
                "maintenance": maintenance,
                "problems": problems_data.get("problems", []),
                "problems_error": problems_data.get("error"),
            }
        )
