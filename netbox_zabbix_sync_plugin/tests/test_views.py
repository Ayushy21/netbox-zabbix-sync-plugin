"""
Test cases for NetBox Zabbix Sync Plugin views.
"""

from django.urls import reverse

from ..models import SynchronizationSettings
from ..testing import PluginViewTestCase
from ..testing.utils import disable_warnings, get_random_string


class SynchronizationSettingsViewTestCase(PluginViewTestCase):
    """Test SynchronizationSettings views."""

    @classmethod
    def setUpTestData(cls):
        """Set up test data for all tests."""
        SynchronizationSettings.objects.create(
            name="View Test 1", remote_runner_url="http://example.com/view1", configuration={"test": "config1"}
        )
        SynchronizationSettings.objects.create(
            name="View Test 2", remote_runner_url="http://example.com/view2", configuration={"test": "config2"}
        )
        SynchronizationSettings.objects.create(name="View Test 3", configuration={"test": "config3"})

    def setUp(self):
        """Set up each test."""
        super().setUp()
        self.base_url = "plugins:netbox_zabbix_sync_plugin:synchronizationsettings"

    def test_list_synchronization_settings(self):
        """Test SynchronizationSettings list view."""
        self.add_permissions("netbox_zabbix_sync_plugin.view_synchronizationsettings")

        url = reverse("plugins:netbox_zabbix_sync_plugin:synchronizationsettings_list")
        response = self.client.get(url)

        self.assertHttpStatus(response, 200)

    def test_list_synchronization_settings_without_permission(self):
        """Test SynchronizationSettings list view without permission."""
        url = reverse("plugins:netbox_zabbix_sync_plugin:synchronizationsettings_list")

        with disable_warnings("django.request"):
            response = self.client.get(url)
            self.assertHttpStatus(response, 403)

    def test_view_synchronization_settings(self):
        """Test SynchronizationSettings detail view."""
        self.add_permissions("netbox_zabbix_sync_plugin.view_synchronizationsettings")

        instance = SynchronizationSettings.objects.first()
        url = reverse("plugins:netbox_zabbix_sync_plugin:synchronizationsettings", kwargs={"pk": instance.pk})
        response = self.client.get(url)

        self.assertHttpStatus(response, 200)
        self.assertEqual(response.context["object"], instance)

    def test_create_synchronization_settings(self):
        """Test creating a SynchronizationSettings via form."""
        self.add_permissions(
            "netbox_zabbix_sync_plugin.add_synchronizationsettings",
            "netbox_zabbix_sync_plugin.view_synchronizationsettings",
        )

        url = reverse("plugins:netbox_zabbix_sync_plugin:synchronizationsettings_add")
        name = f"Created {get_random_string(10)}"

        form_data = self.post_data(
            {
                "name": name,
                "remote_runner_url": "http://example.com/created",
                "configuration": '{"test": "create"}',
            }
        )

        response = self.client.post(url, form_data, follow=True)
        self.assertHttpStatus(response, 200)

        # Verify object was created
        instance = SynchronizationSettings.objects.get(name=name)
        self.assertEqual(instance.name, name)

    def test_create_synchronization_settings_without_permission(self):
        """Test creating a SynchronizationSettings without permission."""
        url = reverse("plugins:netbox_zabbix_sync_plugin:synchronizationsettings_add")

        with disable_warnings("django.request"):
            response = self.client.get(url)
            self.assertHttpStatus(response, 403)

    def test_edit_synchronization_settings(self):
        """Test editing a SynchronizationSettings via form."""
        self.add_permissions(
            "netbox_zabbix_sync_plugin.change_synchronizationsettings",
            "netbox_zabbix_sync_plugin.view_synchronizationsettings",
        )

        instance = SynchronizationSettings.objects.first()
        url = reverse("plugins:netbox_zabbix_sync_plugin:synchronizationsettings_edit", kwargs={"pk": instance.pk})

        new_name = f"Edited {get_random_string(10)}"
        form_data = self.post_data(
            {
                "name": new_name,
                "remote_runner_url": instance.remote_runner_url,
                "configuration": '{"test": "edit"}',
            }
        )

        response = self.client.post(url, form_data, follow=True)
        self.assertHttpStatus(response, 200)

        # Verify object was updated
        instance.refresh_from_db()
        self.assertEqual(instance.name, new_name)

    def test_delete_synchronization_settings(self):
        """Test deleting a SynchronizationSettings."""
        self.add_permissions(
            "netbox_zabbix_sync_plugin.delete_synchronizationsettings",
            "netbox_zabbix_sync_plugin.view_synchronizationsettings",
        )

        instance = SynchronizationSettings.objects.first()
        url = reverse("plugins:netbox_zabbix_sync_plugin:synchronizationsettings_delete", kwargs={"pk": instance.pk})

        # Confirm deletion
        response = self.client.post(url, {"confirm": True}, follow=True)
        self.assertHttpStatus(response, 200)

        # Verify object was deleted
        self.assertFalse(SynchronizationSettings.objects.filter(pk=instance.pk).exists())

    def test_delete_synchronization_settings_without_permission(self):
        """Test deleting a SynchronizationSettings without permission."""
        instance = SynchronizationSettings.objects.first()
        url = reverse("plugins:netbox_zabbix_sync_plugin:synchronizationsettings_delete", kwargs={"pk": instance.pk})

        with disable_warnings("django.request"):
            response = self.client.get(url)
            self.assertHttpStatus(response, 403)


class SynchronizationSettingsFormTestCase(PluginViewTestCase):
    """Test SynchronizationSettings form validation."""

    def setUp(self):
        """Set up each test."""
        super().setUp()
        self.add_permissions(
            "netbox_zabbix_sync_plugin.add_synchronizationsettings",
            "netbox_zabbix_sync_plugin.view_synchronizationsettings",
        )

    def test_form_validation_empty_name(self):
        """Test form validation with empty name."""
        url = reverse("plugins:netbox_zabbix_sync_plugin:synchronizationsettings_add")
        form_data = self.post_data({"name": ""})

        response = self.client.post(url, form_data)
        self.assertHttpStatus(response, 200)  # Form redisplay

        # Should not create object
        self.assertEqual(SynchronizationSettings.objects.filter(name="").count(), 0)

    def test_form_validation_duplicate_name(self):
        """Test form validation with duplicate name."""
        SynchronizationSettings.objects.create(name="Duplicate")

        url = reverse("plugins:netbox_zabbix_sync_plugin:synchronizationsettings_add")
        form_data = self.post_data({"name": "Duplicate"})

        response = self.client.post(url, form_data)
        self.assertHttpStatus(response, 200)  # Form redisplay

        # Should only have one instance with this name
        self.assertEqual(SynchronizationSettings.objects.filter(name="Duplicate").count(), 1)
