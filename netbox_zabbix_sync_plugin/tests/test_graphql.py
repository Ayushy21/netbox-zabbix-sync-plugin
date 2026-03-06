"""
Test cases for NetBox Zabbix Sync Plugin GraphQL API.
"""
from ..models import Netbox_Zabbix_Sync
from ..testing import PluginGraphQLTestCase


class Netbox_Zabbix_SyncGraphQLTestCase(PluginGraphQLTestCase):
    """Test Netbox_Zabbix_Sync GraphQL queries."""

    @classmethod
    def setUpTestData(cls):
        """Set up test data for all tests."""
        Netbox_Zabbix_Sync.objects.create(name='GraphQL Test 1')
        Netbox_Zabbix_Sync.objects.create(name='GraphQL Test 2')
        Netbox_Zabbix_Sync.objects.create(name='GraphQL Test 3')

    def test_query_netboxzabbixsync(self):
        """Test GraphQL query for a single Netbox_Zabbix_Sync."""
        self.add_permissions('netbox_zabbix_sync_plugin.view_netboxzabbixsync')

        instance = Netbox_Zabbix_Sync.objects.first()

        query = (
            "query { "
            "netboxzabbixsync(id: " + str(instance.pk) + ") { "
            "id name "
            "} "
            "}"
        )

        response = self.execute_query(query)
        self.assertIsNone(response.get('errors'))

        data = response['data']['netboxzabbixsync']
        self.assertEqual(data['id'], str(instance.pk))
        self.assertEqual(data['name'], instance.name)

    def test_query_netboxzabbixsync_list(self):
        """Test GraphQL query for list of Netbox_Zabbix_Syncs."""
        self.add_permissions('netbox_zabbix_sync_plugin.view_netboxzabbixsync')

        query = """
        query {
            netboxzabbixsync_list {
                id
                name
            }
        }
        """

        response = self.execute_query(query)
        self.assertIsNone(response.get('errors'))

        data = response['data']['netboxzabbixsync_list']
        self.assertEqual(len(data), 3)
        self.assertIn('id', data[0])
        self.assertIn('name', data[0])

    def test_query_netboxzabbixsync_with_all_fields(self):
        """Test GraphQL query with all available fields."""
        self.add_permissions('netbox_zabbix_sync_plugin.view_netboxzabbixsync')

        instance = Netbox_Zabbix_Sync.objects.first()

        query = (
            "query { "
            "netboxzabbixsync(id: " + str(instance.pk) + ") { "
            "id name created last_updated "
            "} "
            "}"
        )

        response = self.execute_query(query)
        self.assertIsNone(response.get('errors'))

        data = response['data']['netboxzabbixsync']
        self.assertEqual(data['id'], str(instance.pk))
        self.assertEqual(data['name'], instance.name)
        self.assertIsNotNone(data['created'])
        self.assertIsNotNone(data['last_updated'])

