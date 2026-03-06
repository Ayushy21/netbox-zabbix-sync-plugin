from dcim.models import Device
from django.urls import reverse
from netbox.plugins import PluginTemplateExtension


class DeviceSynchronizeButton(PluginTemplateExtension):
    models = ["dcim.device"]

    def buttons(self):
        object: Device = self.context["object"]
        url = reverse("plugins:netbox_zabbix_sync_plugin:schedule_synchronization")

        return self.render(
            "inc/devices/additional_buttons.html",
            extra_context={
                "url": url,
                "object": object,
            },
        )


template_extensions = [DeviceSynchronizeButton]
