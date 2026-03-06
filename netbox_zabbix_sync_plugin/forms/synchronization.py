"""
Forms for synchronization scheduling.

For more information on NetBox forms, see:
https://docs.netbox.dev/en/stable/plugins/development/forms/
"""

from dcim.models import Device, DeviceType, Site, SiteGroup
from django import forms
from utilities.forms.fields import DynamicModelChoiceField, DynamicModelMultipleChoiceField

from ..models import SynchronizationRunner, SynchronizationSettings


class ScheduleSynchronizationForm(forms.Form):
    """
    Form for scheduling a synchronization job.

    Allows users to select a runner, settings, and optionally filter
    devices by device, device type, site, or site group.
    """

    runner = DynamicModelChoiceField(
        queryset=SynchronizationRunner.objects.all(),
        required=True,
        label="Synchronization Runner",
        help_text="Select the runner that will execute this synchronization",
    )
    settings = DynamicModelChoiceField(
        queryset=SynchronizationSettings.objects.all(),
        required=False,
        label="Synchronization Settings",
        help_text="Optional settings to use for this synchronization",
    )

    # Device filtering options
    device = DynamicModelMultipleChoiceField(
        queryset=Device.objects.all(),
        required=False,
        label="Devices",
        help_text="Select specific devices to synchronize",
    )
    device_type = DynamicModelMultipleChoiceField(
        queryset=DeviceType.objects.all(),
        required=False,
        label="Device Types",
        help_text="Synchronize all devices of these types",
    )
    site = DynamicModelMultipleChoiceField(
        queryset=Site.objects.all(),
        required=False,
        label="Sites",
        help_text="Synchronize all devices in these sites",
    )
    site_group = DynamicModelMultipleChoiceField(
        queryset=SiteGroup.objects.all(),
        required=False,
        label="Site Groups",
        help_text="Synchronize all devices in these site groups",
    )

    def clean(self):
        """Validate that at least one filtering option is selected."""
        cleaned_data = super().clean()
        device = cleaned_data.get("device")
        device_type = cleaned_data.get("device_type")
        site = cleaned_data.get("site")
        site_group = cleaned_data.get("site_group")

        # Check if at least one filter is provided
        if not any([device, device_type, site, site_group]):
            raise forms.ValidationError(
                "Please select at least one device, device type, site, or site group to synchronize."
            )

        return cleaned_data
