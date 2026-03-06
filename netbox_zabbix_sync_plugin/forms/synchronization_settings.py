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
from utilities.forms.fields import CommentField

from ..models import SynchronizationSettings


class SynchronizationSettingsForm(NetBoxModelForm):
    """Form for creating and editing SynchronizationSettings objects."""

    comments = CommentField()

    class Meta:
        model = SynchronizationSettings
        fields = (
            "name",
            "remote_runner_url",
            "remote_runner_token",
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

    name = forms.CharField(
        required=False,
        label="Name"
    )


class SynchronizationSettingsImportForm(NetBoxModelImportForm):
    """Form for importing SynchronizationSettings via CSV."""

    class Meta:
        model = SynchronizationSettings
        fields = (
            "name",
            "remote_runner_url",
            "remote_runner_token",
            "configuration",
        )


class SynchronizationSettingsBulkEditForm(NetBoxModelBulkEditForm):
    """Form for bulk editing SynchronizationSettings objects."""

    model = SynchronizationSettings

    remote_runner_url = forms.URLField(
        required=False,
        label="Remote Runner URL"
    )
    remote_runner_token = forms.CharField(
        required=False,
        label="Remote Runner Token"
    )
    configuration = forms.JSONField(
        required=False,
        label="Configuration"
    )

    class Meta:
        nullable_fields = (
            "remote_runner_url",
            "remote_runner_token",
            "configuration",
        )
