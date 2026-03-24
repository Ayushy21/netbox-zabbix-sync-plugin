"""
Views for Connect Config management.

Display and edit connect config (NetBox/Zabbix credentials) stored on the webserver.
"""

import logging

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.generic import View

from ..forms.connect_config import ConnectConfigEditForm
from ..models import SynchronizationRunner
from ..services import WebserverError
from ..services.hmac_client import HMACClient
from ..services.masking import SENSITIVE_FIELDS, mask_value

logger = logging.getLogger(__name__)


class ConnectConfigView(View):
    """Display connect config with masked sensitive fields."""

    template_name = "netbox_zabbix_sync_plugin/connect_config.html"

    def get(self, request, pk):
        runner = get_object_or_404(SynchronizationRunner, pk=pk)
        client = HMACClient(runner.url, runner.token)

        try:
            response = client.get("/connect_config")
            config = response.get("config", {})
        except WebserverError as e:
            messages.error(request, e.message)
            return redirect(runner.get_absolute_url())
        except Exception:
            logger.exception("Unexpected error fetching connect config for runner %s", pk)
            messages.error(request, "An unexpected error occurred.")
            return redirect(runner.get_absolute_url())

        # Mask sensitive fields for display
        masked_config = {}
        for key, value in config.items():
            if key in SENSITIVE_FIELDS and value:
                masked_config[key] = mask_value(str(value))
            else:
                masked_config[key] = value

        return render(
            request,
            self.template_name,
            {"runner": runner, "config": masked_config},
        )


class ConnectConfigEditView(View):
    """Edit connect config and send PATCH with only changed fields."""

    template_name = "netbox_zabbix_sync_plugin/connect_config_edit.html"

    def _get_current_config(self, runner):
        client = HMACClient(runner.url, runner.token)
        response = client.get("/connect_config")
        return response.get("config", {})

    def get(self, request, pk):
        runner = get_object_or_404(SynchronizationRunner, pk=pk)

        try:
            config = self._get_current_config(runner)
        except WebserverError as e:
            messages.error(request, e.message)
            return redirect(runner.get_absolute_url())
        except Exception:
            logger.exception("Unexpected error fetching connect config for runner %s", pk)
            messages.error(request, "An unexpected error occurred.")
            return redirect(runner.get_absolute_url())

        # Determine auth type from current config
        auth_type = "token" if config.get("zabbix_token") else "userpass"

        form = ConnectConfigEditForm(
            initial={
                "netbox_url": config.get("netbox_url", ""),
                "zabbix_url": config.get("zabbix_url", ""),
                "zabbix_auth_type": auth_type,
                "zabbix_user": config.get("zabbix_user", ""),
            }
        )
        return render(request, self.template_name, {"form": form, "runner": runner})

    def post(self, request, pk):
        runner = get_object_or_404(SynchronizationRunner, pk=pk)
        form = ConnectConfigEditForm(request.POST)

        if not form.is_valid():
            return render(request, self.template_name, {"form": form, "runner": runner})

        try:
            original = self._get_current_config(runner)
        except WebserverError as e:
            messages.error(request, e.message)
            return render(request, self.template_name, {"form": form, "runner": runner})
        except Exception:
            logger.exception("Unexpected error fetching connect config for runner %s", pk)
            messages.error(request, "An unexpected error occurred.")
            return render(request, self.template_name, {"form": form, "runner": runner})

        payload = form.get_patch_payload(original)
        if not payload:
            messages.info(request, "No changes detected.")
            return redirect("plugins:netbox_zabbix_sync_plugin:connect_config", pk=pk)

        client = HMACClient(runner.url, runner.token)
        try:
            client.patch("/connect_config", payload)
        except WebserverError as e:
            messages.error(request, e.message)
            return render(request, self.template_name, {"form": form, "runner": runner})
        except Exception:
            logger.exception("Unexpected error patching connect config for runner %s", pk)
            messages.error(request, "An unexpected error occurred.")
            return render(request, self.template_name, {"form": form, "runner": runner})

        messages.success(request, "Connect configuration updated.")
        return redirect("plugins:netbox_zabbix_sync_plugin:connect_config", pk=pk)
