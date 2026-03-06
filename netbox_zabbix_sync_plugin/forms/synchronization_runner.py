"""
Forms for SynchronizationRunner model.

For more information on NetBox forms, see:
https://docs.netbox.dev/en/stable/plugins/development/forms/
"""

from dcim.models import Device
from django import forms
from netbox.forms import (
    NetBoxModelBulkEditForm,
    NetBoxModelFilterSetForm,
    NetBoxModelForm,
    NetBoxModelImportForm,
)
from utilities.forms.fields import CommentField, DynamicModelChoiceField

from ..models import SynchronizationRunner


class SynchronizationRunnerForm(NetBoxModelForm):
    """Form for creating and editing SynchronizationRunner objects."""

    device = DynamicModelChoiceField(
        queryset=Device.objects.all(),
        required=False,
        label="Device",
        help_text="Optional device binding for this runner",
    )
    comments = CommentField()

    class Meta:
        model = SynchronizationRunner
        fields = (
            "name",
            "description",
            "url",
            "token",
            "device",
            "tags",
            "comments",
        )
        widgets = {
            "token": forms.PasswordInput(render_value=True),
        }


class SynchronizationRunnerFilterForm(NetBoxModelFilterSetForm):
    """Filter form for SynchronizationRunner list view."""

    model = SynchronizationRunner

    name = forms.CharField(required=False, label="Name")
    device_id = DynamicModelChoiceField(queryset=Device.objects.all(), required=False, label="Device")


class SynchronizationRunnerImportForm(NetBoxModelImportForm):
    """Form for importing SynchronizationRunner via CSV."""

    device = forms.ModelChoiceField(
        queryset=Device.objects.all(), to_field_name="name", required=False, help_text="Device name"
    )

    class Meta:
        model = SynchronizationRunner
        fields = (
            "name",
            "description",
            "url",
            "token",
            "device",
        )


class SynchronizationRunnerBulkEditForm(NetBoxModelBulkEditForm):
    """Form for bulk editing SynchronizationRunner objects."""

    model = SynchronizationRunner

    description = forms.CharField(required=False, label="Description")
    url = forms.URLField(required=False, label="URL")
    token = forms.CharField(required=False, label="Token", widget=forms.PasswordInput(render_value=True))
    device = DynamicModelChoiceField(queryset=Device.objects.all(), required=False, label="Device")

    class Meta:
        nullable_fields = (
            "description",
            "url",
            "token",
            "device",
        )
