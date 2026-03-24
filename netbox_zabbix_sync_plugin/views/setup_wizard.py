"""
Views for the Setup Wizard.

Three-step wizard using Django session to track state:
- Step 1: Webserver URL + HMAC token, validate via health check, create Runner
- Step 2: Connect config (NetBox/Zabbix credentials), POST to /connect_config
- Step 3: Sync config options, POST to /sync_config
"""

import logging

from django.contrib import messages
from django.shortcuts import redirect, render
from django.views.generic import View

from ..forms.setup_wizard import (
    SYNC_CONFIG_CATEGORIES,
    SetupWizardStep1Form,
    SetupWizardStep2Form,
    SetupWizardStep3Form,
)
from ..models import SynchronizationRunner
from ..services import WebserverError
from ..services.hmac_client import HMACClient

logger = logging.getLogger(__name__)

SESSION_RUNNER_ID = "wizard_runner_id"
SESSION_STEP = "wizard_step"


class SetupWizardStep1View(View):
    """Step 1: Collect webserver URL + HMAC token, validate connectivity."""

    template_name = "netbox_zabbix_sync_plugin/setup_wizard_step1.html"

    def get(self, request):
        form = SetupWizardStep1Form()
        return render(request, self.template_name, {"form": form})

    def post(self, request):
        form = SetupWizardStep1Form(request.POST)
        if not form.is_valid():
            return render(request, self.template_name, {"form": form})

        url = form.cleaned_data["url"]
        token = form.cleaned_data["token"]

        # Validate connectivity via health check
        client = HMACClient(url, token)
        try:
            client.health_check()
        except WebserverError as e:
            messages.error(request, e.message)
            return render(request, self.template_name, {"form": form})
        except Exception:
            logger.exception("Unexpected error during health check for %s", url)
            messages.error(request, "An unexpected error occurred while connecting to the webserver.")
            return render(request, self.template_name, {"form": form})

        # Create or update the Runner
        runner, _created = SynchronizationRunner.objects.update_or_create(
            url=url,
            defaults={"name": f"Runner ({url})", "token": token},
        )

        # Store wizard state in session
        request.session[SESSION_RUNNER_ID] = runner.pk
        request.session[SESSION_STEP] = 2

        return redirect("plugins:netbox_zabbix_sync_plugin:setup_wizard_step2")


class SetupWizardStep2View(View):
    """Step 2: Collect connect config and POST to /connect_config."""

    template_name = "netbox_zabbix_sync_plugin/setup_wizard_step2.html"

    def _get_runner(self, request):
        runner_id = request.session.get(SESSION_RUNNER_ID)
        step = request.session.get(SESSION_STEP, 0)
        if not runner_id or step < 2:
            return None
        try:
            return SynchronizationRunner.objects.get(pk=runner_id)
        except SynchronizationRunner.DoesNotExist:
            return None

    def get(self, request):
        runner = self._get_runner(request)
        if not runner:
            messages.warning(request, "Wizard session expired, please start again.")
            return redirect("plugins:netbox_zabbix_sync_plugin:setup_wizard_step1")
        form = SetupWizardStep2Form()
        return render(request, self.template_name, {"form": form, "runner": runner})

    def post(self, request):
        runner = self._get_runner(request)
        if not runner:
            messages.warning(request, "Wizard session expired, please start again.")
            return redirect("plugins:netbox_zabbix_sync_plugin:setup_wizard_step1")

        form = SetupWizardStep2Form(request.POST)
        if not form.is_valid():
            return render(request, self.template_name, {"form": form, "runner": runner})

        client = HMACClient(runner.url, runner.token)
        payload = form.get_connect_config_payload()
        try:
            client.post("/connect_config", payload)
        except WebserverError as e:
            messages.error(request, e.message)
            return render(request, self.template_name, {"form": form, "runner": runner})
        except Exception:
            logger.exception("Unexpected error posting connect config for runner %s", runner.pk)
            messages.error(request, "An unexpected error occurred while saving credentials.")
            return render(request, self.template_name, {"form": form, "runner": runner})

        request.session[SESSION_STEP] = 3
        return redirect("plugins:netbox_zabbix_sync_plugin:setup_wizard_step3")


class SetupWizardStep3View(View):
    """Step 3: Collect sync config and POST to /sync_config."""

    template_name = "netbox_zabbix_sync_plugin/setup_wizard_step3.html"

    def _get_runner(self, request):
        runner_id = request.session.get(SESSION_RUNNER_ID)
        step = request.session.get(SESSION_STEP, 0)
        if not runner_id or step < 3:
            return None
        try:
            return SynchronizationRunner.objects.get(pk=runner_id)
        except SynchronizationRunner.DoesNotExist:
            return None

    def get(self, request):
        runner = self._get_runner(request)
        if not runner:
            messages.warning(request, "Wizard session expired, please start again.")
            return redirect("plugins:netbox_zabbix_sync_plugin:setup_wizard_step1")
        form = SetupWizardStep3Form()
        return render(
            request,
            self.template_name,
            {"form": form, "runner": runner, "categories": SYNC_CONFIG_CATEGORIES},
        )

    def post(self, request):
        runner = self._get_runner(request)
        if not runner:
            messages.warning(request, "Wizard session expired, please start again.")
            return redirect("plugins:netbox_zabbix_sync_plugin:setup_wizard_step1")

        form = SetupWizardStep3Form(request.POST)
        if not form.is_valid():
            return render(
                request,
                self.template_name,
                {"form": form, "runner": runner, "categories": SYNC_CONFIG_CATEGORIES},
            )

        client = HMACClient(runner.url, runner.token)
        payload = form.get_sync_config_payload()
        try:
            client.post("/sync_config", payload)
        except WebserverError as e:
            messages.error(request, e.message)
            return render(
                request,
                self.template_name,
                {"form": form, "runner": runner, "categories": SYNC_CONFIG_CATEGORIES},
            )
        except Exception:
            logger.exception("Unexpected error posting sync config for runner %s", runner.pk)
            messages.error(request, "An unexpected error occurred while saving sync configuration.")
            return render(
                request,
                self.template_name,
                {"form": form, "runner": runner, "categories": SYNC_CONFIG_CATEGORIES},
            )

        # Clean up wizard session state
        request.session.pop(SESSION_RUNNER_ID, None)
        request.session.pop(SESSION_STEP, None)

        messages.success(request, "Setup wizard completed successfully.")
        return render(
            request,
            "netbox_zabbix_sync_plugin/setup_wizard_complete.html",
            {"runner": runner},
        )
