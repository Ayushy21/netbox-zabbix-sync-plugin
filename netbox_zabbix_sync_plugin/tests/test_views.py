"""
Test cases for NetBox Zabbix Sync Plugin views.
"""

from django.urls import reverse

from ..models import Netbox_Zabbix_Sync
from ..testing import PluginViewTestCase
from ..testing.utils import disable_warnings, get_random_string


class Netbox_Zabbix_SyncViewTestCase(PluginViewTestCase):
    """Test Netbox_Zabbix_Sync views."""

    @classmethod
    def setUpTestData(cls):
        """Set up test data for all tests."""
        Netbox_Zabbix_Sync.objects.create(name='View Test 1')
        Netbox_Zabbix_Sync.objects.create(name='View Test 2')
        Netbox_Zabbix_Sync.objects.create(name='View Test 3')

    def setUp(self):
        """Set up each test."""
        super().setUp()
        self.base_url = 'plugins:netbox_zabbix_sync_plugin:netboxzabbixsync'

    def test_list_netboxzabbixsyncs(self):
        """Test Netbox_Zabbix_Sync list view."""
        self.add_permissions('netbox_zabbix_sync_plugin.view_netboxzabbixsync')

        url = reverse('plugins:netbox_zabbix_sync_plugin:netboxzabbixsync_list')
        response = self.client.get(url)

        self.assertHttpStatus(response, 200)

    def test_list_netboxzabbixsyncs_without_permission(self):
        """Test Netbox_Zabbix_Sync list view without permission."""
        url = reverse('plugins:netbox_zabbix_sync_plugin:netboxzabbixsync_list')

        with disable_warnings('django.request'):
            response = self.client.get(url)
            self.assertHttpStatus(response, 403)

    def test_view_netboxzabbixsync(self):
        """Test Netbox_Zabbix_Sync detail view."""
        self.add_permissions('netbox_zabbix_sync_plugin.view_netboxzabbixsync')

        instance = Netbox_Zabbix_Sync.objects.first()
        url = reverse('plugins:netbox_zabbix_sync_plugin:netboxzabbixsync', kwargs={'pk': instance.pk})
        response = self.client.get(url)

        self.assertHttpStatus(response, 200)
        self.assertEqual(response.context['object'], instance)

    def test_create_netboxzabbixsync(self):
        """Test creating a Netbox_Zabbix_Sync via form."""
        self.add_permissions(
            'netbox_zabbix_sync_plugin.add_netboxzabbixsync',
            'netbox_zabbix_sync_plugin.view_netboxzabbixsync'
        )

        url = reverse('plugins:netbox_zabbix_sync_plugin:netboxzabbixsync_add')
        name = f'Created {get_random_string(10)}'

        form_data = self.post_data({
            'name': name,
        })

        response = self.client.post(url, form_data, follow=True)
        self.assertHttpStatus(response, 200)

        # Verify object was created
        instance = Netbox_Zabbix_Sync.objects.get(name=name)
        self.assertEqual(instance.name, name)

    def test_create_netboxzabbixsync_without_permission(self):
        """Test creating a Netbox_Zabbix_Sync without permission."""
        url = reverse('plugins:netbox_zabbix_sync_plugin:netboxzabbixsync_add')

        with disable_warnings('django.request'):
            response = self.client.get(url)
            self.assertHttpStatus(response, 403)

    def test_edit_netboxzabbixsync(self):
        """Test editing a Netbox_Zabbix_Sync via form."""
        self.add_permissions(
            'netbox_zabbix_sync_plugin.change_netboxzabbixsync',
            'netbox_zabbix_sync_plugin.view_netboxzabbixsync'
        )

        instance = Netbox_Zabbix_Sync.objects.first()
        url = reverse('plugins:netbox_zabbix_sync_plugin:netboxzabbixsync_edit', kwargs={'pk': instance.pk})

        new_name = f'Edited {get_random_string(10)}'
        form_data = self.post_data({
            'name': new_name,
        })

        response = self.client.post(url, form_data, follow=True)
        self.assertHttpStatus(response, 200)

        # Verify object was updated
        instance.refresh_from_db()
        self.assertEqual(instance.name, new_name)

    def test_delete_netboxzabbixsync(self):
        """Test deleting a Netbox_Zabbix_Sync."""
        self.add_permissions(
            'netbox_zabbix_sync_plugin.delete_netboxzabbixsync',
            'netbox_zabbix_sync_plugin.view_netboxzabbixsync'
        )

        instance = Netbox_Zabbix_Sync.objects.first()
        url = reverse('plugins:netbox_zabbix_sync_plugin:netboxzabbixsync_delete', kwargs={'pk': instance.pk})

        # Confirm deletion
        response = self.client.post(url, {'confirm': True}, follow=True)
        self.assertHttpStatus(response, 200)

        # Verify object was deleted
        self.assertFalse(
            Netbox_Zabbix_Sync.objects.filter(pk=instance.pk).exists()
        )

    def test_delete_netboxzabbixsync_without_permission(self):
        """Test deleting a Netbox_Zabbix_Sync without permission."""
        instance = Netbox_Zabbix_Sync.objects.first()
        url = reverse('plugins:netbox_zabbix_sync_plugin:netboxzabbixsync_delete', kwargs={'pk': instance.pk})

        with disable_warnings('django.request'):
            response = self.client.get(url)
            self.assertHttpStatus(response, 403)


class Netbox_Zabbix_SyncFormTestCase(PluginViewTestCase):
    """Test Netbox_Zabbix_Sync form validation."""

    def setUp(self):
        """Set up each test."""
        super().setUp()
        self.add_permissions(
            'netbox_zabbix_sync_plugin.add_netboxzabbixsync',
            'netbox_zabbix_sync_plugin.view_netboxzabbixsync'
        )

    def test_form_validation_empty_name(self):
        """Test form validation with empty name."""
        url = reverse('plugins:netbox_zabbix_sync_plugin:netboxzabbixsync_add')
        form_data = self.post_data({'name': ''})

        response = self.client.post(url, form_data)
        self.assertHttpStatus(response, 200)  # Form redisplay

        # Should not create object
        self.assertEqual(Netbox_Zabbix_Sync.objects.filter(name='').count(), 0)

    def test_form_validation_duplicate_name(self):
        """Test form validation with duplicate name."""
        Netbox_Zabbix_Sync.objects.create(name='Duplicate')

        url = reverse('plugins:netbox_zabbix_sync_plugin:netboxzabbixsync_add')
        form_data = self.post_data({'name': 'Duplicate'})

        response = self.client.post(url, form_data)
        self.assertHttpStatus(response, 200)  # Form redisplay

        # Should only have one instance with this name
        self.assertEqual(Netbox_Zabbix_Sync.objects.filter(name='Duplicate').count(), 1)
