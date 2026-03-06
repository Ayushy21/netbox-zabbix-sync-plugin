"""
Test cases for NetBox Zabbix Sync Plugin REST API.
"""
from ..models import Netbox_Zabbix_Sync
from ..testing import PluginAPITestCase
from ..testing.utils import disable_warnings, get_random_string


class Netbox_Zabbix_SyncAPITestCase(PluginAPITestCase):
    """Test Netbox_Zabbix_Sync API endpoints."""

    @classmethod
    def setUpTestData(cls):
        """Set up test data for all tests."""
        Netbox_Zabbix_Sync.objects.create(name='API Test 1')
        Netbox_Zabbix_Sync.objects.create(name='API Test 2')
        Netbox_Zabbix_Sync.objects.create(name='API Test 3')

    def setUp(self):
        """Set up each test."""
        super().setUp()
        self.list_url_name = 'plugins-api:netbox_zabbix_sync_plugin-api:netboxzabbixsync-list'
        self.detail_url_name = 'plugins-api:netbox_zabbix_sync_plugin-api:netboxzabbixsync-detail'

    def test_list_netboxzabbixsyncs(self):
        """Test GET request to list Netbox_Zabbix_Syncs."""
        self.add_permissions('netbox_zabbix_sync_plugin.view_netboxzabbixsync')

        url = self._get_list_url()
        response = self.client.get(url)

        self.assertHttpStatus(response, 200)
        self.assertEqual(response.data['count'], 3)
        self.assertIn('results', response.data)

    def test_list_netboxzabbixsyncs_without_permission(self):
        """Test GET request without permission."""
        url = self._get_list_url()

        with disable_warnings('django.request'):
            response = self.client.get(url)
            self.assertHttpStatus(response, 403)

    def test_get_netboxzabbixsync(self):
        """Test GET request for a single Netbox_Zabbix_Sync."""
        self.add_permissions('netbox_zabbix_sync_plugin.view_netboxzabbixsync')

        instance = Netbox_Zabbix_Sync.objects.first()
        url = self._get_detail_url(instance)
        response = self.client.get(url)

        self.assertHttpStatus(response, 200)
        self.assertEqual(response.data['id'], instance.pk)
        self.assertEqual(response.data['name'], instance.name)

    def test_create_netboxzabbixsync(self):
        """Test POST request to create a Netbox_Zabbix_Sync."""
        self.add_permissions('netbox_zabbix_sync_plugin.add_netboxzabbixsync')

        url = self._get_list_url()
        name = f'API Created {get_random_string(10)}'

        data = {
            'name': name,
        }

        response = self.client.post(url, data, format='json')
        self.assertHttpStatus(response, 201)

        # Verify object was created
        instance = Netbox_Zabbix_Sync.objects.get(name=name)
        self.assertEqual(instance.name, name)
        self.assertEqual(response.data['id'], instance.pk)

    def test_create_netboxzabbixsync_without_permission(self):
        """Test POST request without permission."""
        url = self._get_list_url()

        with disable_warnings('django.request'):
            response = self.client.post(url, {'name': 'Test'}, format='json')
            self.assertHttpStatus(response, 403)

    def test_bulk_create_netboxzabbixsyncs(self):
        """Test bulk creation via API."""
        self.add_permissions('netbox_zabbix_sync_plugin.add_netboxzabbixsync')

        url = self._get_list_url()
        data = [
            {'name': f'Bulk {i}'} for i in range(1, 4)
        ]

        response = self.client.post(url, data, format='json')
        self.assertHttpStatus(response, 201)
        self.assertEqual(len(response.data), 3)

        # Verify objects were created
        for item in data:
            self.assertTrue(
                Netbox_Zabbix_Sync.objects.filter(name=item['name']).exists()
            )

    def test_update_netboxzabbixsync(self):
        """Test PATCH request to update a Netbox_Zabbix_Sync."""
        self.add_permissions('netbox_zabbix_sync_plugin.change_netboxzabbixsync')

        instance = Netbox_Zabbix_Sync.objects.first()
        url = self._get_detail_url(instance)
        new_name = f'Updated {get_random_string(10)}'

        data = {'name': new_name}

        response = self.client.patch(url, data, format='json')
        self.assertHttpStatus(response, 200)

        # Verify object was updated
        instance.refresh_from_db()
        self.assertEqual(instance.name, new_name)

    def test_update_netboxzabbixsync_without_permission(self):
        """Test PATCH request without permission."""
        instance = Netbox_Zabbix_Sync.objects.first()
        url = self._get_detail_url(instance)

        with disable_warnings('django.request'):
            response = self.client.patch(url, {'name': 'Test'}, format='json')
            self.assertHttpStatus(response, 403)

    def test_delete_netboxzabbixsync(self):
        """Test DELETE request to remove a Netbox_Zabbix_Sync."""
        self.add_permissions('netbox_zabbix_sync_plugin.delete_netboxzabbixsync')

        instance = Netbox_Zabbix_Sync.objects.first()
        url = self._get_detail_url(instance)

        response = self.client.delete(url)
        self.assertHttpStatus(response, 204)

        # Verify object was deleted
        self.assertFalse(
            Netbox_Zabbix_Sync.objects.filter(pk=instance.pk).exists()
        )

    def test_delete_netboxzabbixsync_without_permission(self):
        """Test DELETE request without permission."""
        instance = Netbox_Zabbix_Sync.objects.first()
        url = self._get_detail_url(instance)

        with disable_warnings('django.request'):
            response = self.client.delete(url)
            self.assertHttpStatus(response, 403)

    def test_options_netboxzabbixsync(self):
        """Test OPTIONS request for list endpoint."""
        self.add_permissions('netbox_zabbix_sync_plugin.view_netboxzabbixsync')

        url = self._get_list_url()
        response = self.client.options(url)

        self.assertHttpStatus(response, 200)


class Netbox_Zabbix_SyncAPIValidationTestCase(PluginAPITestCase):
    """Test Netbox_Zabbix_Sync API validation."""

    def setUp(self):
        """Set up each test."""
        super().setUp()
        self.add_permissions('netbox_zabbix_sync_plugin.add_netboxzabbixsync')
        self.list_url_name = 'plugins-api:netbox_zabbix_sync_plugin-api:netboxzabbixsync-list'

    def test_create_with_empty_name(self):
        """Test that API validates empty name."""
        url = self._get_list_url()
        data = {'name': ''}

        response = self.client.post(url, data, format='json')
        self.assertHttpStatus(response, 400)
        self.assertIn('name', response.data)

    def test_create_with_duplicate_name(self):
        """Test that API validates duplicate names."""
        Netbox_Zabbix_Sync.objects.create(name='Duplicate')

        url = self._get_list_url()
        data = {'name': 'Duplicate'}

        response = self.client.post(url, data, format='json')
        self.assertHttpStatus(response, 400)

    def test_create_with_missing_required_field(self):
        """Test that API validates required fields."""
        url = self._get_list_url()
        data = {}  # Missing name

        response = self.client.post(url, data, format='json')
        self.assertHttpStatus(response, 400)
        self.assertIn('name', response.data)

