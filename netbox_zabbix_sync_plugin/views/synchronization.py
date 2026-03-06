"""
Views for synchronization scheduling and execution.

For more information on NetBox views, see:
https://docs.netbox.dev/en/stable/plugins/development/views/
"""

from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.generic import View

from ..forms.synchronization import ScheduleSynchronizationForm


class ScheduleSynchronizationView(View):
    """
    Custom view for scheduling synchronization jobs.

    This view presents a form allowing users to select:
    - A synchronization runner (required)
    - Optional synchronization settings
    - Device filters (device, device type, site, site group)

    The form validates that at least one filter is selected and then
    schedules a synchronization job (to be implemented).
    """

    def get(self, request):
        """Display the synchronization scheduling form."""
        form = ScheduleSynchronizationForm(initial=request.GET)

        # Pre-populate device if provided in query params
        device_id = request.GET.get("device")
        if device_id:
            form.fields["device"].initial = [device_id]

        return render(
            request,
            "netbox_zabbix_sync_plugin/schedule_synchronization.html",
            {
                "form": form,
            },
        )

    def post(self, request):
        """Process the synchronization scheduling form."""
        form = ScheduleSynchronizationForm(request.POST)

        if form.is_valid():
            runner = form.cleaned_data["runner"]
            settings = form.cleaned_data.get("settings")
            devices = form.cleaned_data.get("device", [])
            device_types = form.cleaned_data.get("device_type", [])
            sites = form.cleaned_data.get("site", [])
            site_groups = form.cleaned_data.get("site_group", [])

            # Build a summary of what will be synchronized
            summary_parts = []
            if devices:
                summary_parts.append(f"{len(devices)} device(s)")
            if device_types:
                summary_parts.append(f"{len(device_types)} device type(s)")
            if sites:
                summary_parts.append(f"{len(sites)} site(s)")
            if site_groups:
                summary_parts.append(f"{len(site_groups)} site group(s)")

            summary = ", ".join(summary_parts)

            # TODO: Actually schedule the synchronization job here
            # For now, just show a success message
            messages.success(
                request,
                f"Synchronization scheduled for {summary} using runner '{runner.name}'"
                + (f" with settings '{settings.name}'" if settings else ""),
            )

            # Redirect to the runner detail page
            return redirect(runner.get_absolute_url())

        # If form is invalid, re-render with errors
        return render(
            request,
            "netbox_zabbix_sync_plugin/schedule_synchronization.html",
            {
                "form": form,
            },
        )
