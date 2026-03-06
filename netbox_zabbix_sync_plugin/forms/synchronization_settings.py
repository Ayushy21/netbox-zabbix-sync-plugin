"""
Forms for SynchronizationSettings model.

For more information on NetBox forms, see:
https://docs.netbox.dev/en/stable/plugins/development/forms/
"""

from django import forms
from netbox.forms import (
    NetBoxModelBulkEditForm,
    NetBoxModelFilterSetForm,
    NetBoxModelForm,
    NetBoxModelImportForm,
)
from utilities.forms.fields import CommentField, DynamicModelChoiceField

from ..models import SynchronizationRunner, SynchronizationSettings


class SynchronizationSettingsForm(NetBoxModelForm):
    """Form for creating and editing SynchronizationSettings objects."""

    runner = DynamicModelChoiceField(
        queryset=SynchronizationRunner.objects.all(),
        required=False,
        label="Runner",
        help_text="Optional synchronization runner for this configuration",
    )
    comments = CommentField()

    class Meta:
        model = SynchronizationSettings
        fields = (
            "name",
            "runner",
            "configuration",
            "tags",
            "comments",
        )
        widgets = {
            "configuration": forms.Textarea(attrs={"rows": 5}),
        }
        help_texts = {
            "configuration": "Enter configuration as JSON",
        }


class SynchronizationSettingsFilterForm(NetBoxModelFilterSetForm):
    """Filter form for SynchronizationSettings list view."""

    model = SynchronizationSettings

    name = forms.CharField(required=False, label="Name")
    runner_id = DynamicModelChoiceField(
        queryset=SynchronizationRunner.objects.all(),
        required=False,
        label="Runner",
    )


class SynchronizationSettingsImportForm(NetBoxModelImportForm):
    """Form for importing SynchronizationSettings via CSV."""

    runner = forms.ModelChoiceField(
        queryset=SynchronizationRunner.objects.all(),
        to_field_name="name",
        required=False,
        help_text="Runner name",
    )

    class Meta:
        model = SynchronizationSettings
        fields = (
            "name",
            "runner",
            "configuration",
        )


class SynchronizationSettingsBulkEditForm(NetBoxModelBulkEditForm):
    """Form for bulk editing SynchronizationSettings objects."""

    model = SynchronizationSettings

    runner = DynamicModelChoiceField(
        queryset=SynchronizationRunner.objects.all(),
        required=False,
        label="Runner",
    )
    configuration = forms.JSONField(required=False, label="Configuration")

    class Meta:
        nullable_fields = (
            "runner",
            "configuration",
        )
