"""
Forms for SynchronizationRunner model.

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

from ..models import SynchronizationRunner


class SynchronizationRunnerForm(NetBoxModelForm):
    """Form for creating and editing SynchronizationRunner objects."""

    comments = CommentField()

    class Meta:
        model = SynchronizationRunner
        fields = (
            "name",
            "description",
            "url",
            "token",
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


class SynchronizationRunnerImportForm(NetBoxModelImportForm):
    """Form for importing SynchronizationRunner via CSV."""

    class Meta:
        model = SynchronizationRunner
        fields = (
            "name",
            "description",
            "url",
            "token",
        )


class SynchronizationRunnerBulkEditForm(NetBoxModelBulkEditForm):
    """Form for bulk editing SynchronizationRunner objects."""

    model = SynchronizationRunner

    description = forms.CharField(required=False, label="Description")
    url = forms.URLField(required=False, label="URL", assume_scheme="http")
    token = forms.CharField(required=False, label="Token", widget=forms.PasswordInput(render_value=True))

    class Meta:
        nullable_fields = (
            "description",
            "url",
            "token",
        )
