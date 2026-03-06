"""
Test cases for NetBox Zabbix Sync Plugin GraphQL API.
"""

from ..models import SynchronizationSettings
from ..testing import PluginGraphQLTestCase


class SynchronizationSettingsGraphQLTestCase(PluginGraphQLTestCase):
    """Test SynchronizationSettings GraphQL queries."""

    @classmethod
    def setUpTestData(cls):
        """Set up test data for all tests."""
        SynchronizationSettings.objects.create(
            name="GraphQL Test 1", remote_runner_url="http://example.com/graphql1", configuration={"test": "config1"}
        )
        SynchronizationSettings.objects.create(
            name="GraphQL Test 2", remote_runner_url="http://example.com/graphql2", configuration={"test": "config2"}
        )
        SynchronizationSettings.objects.create(name="GraphQL Test 3", configuration={"test": "config3"})

    def test_query_synchronization_settings(self):
        """Test GraphQL query for a single SynchronizationSettings."""
        self.add_permissions("netbox_zabbix_sync_plugin.view_synchronizationsettings")

        instance = SynchronizationSettings.objects.first()

        query = "query { synchronizationsettings(id: " + str(instance.pk) + ") { id name } }"

        response = self.execute_query(query)
        self.assertIsNone(response.get("errors"))

        data = response["data"]["synchronizationsettings"]
        self.assertEqual(data["id"], str(instance.pk))
        self.assertEqual(data["name"], instance.name)

    def test_query_synchronization_settings_list(self):
        """Test GraphQL query for list of SynchronizationSettings."""
        self.add_permissions("netbox_zabbix_sync_plugin.view_synchronizationsettings")

        query = """
        query {
            synchronizationsettings_list {
                id
                name
            }
        }
        """

        response = self.execute_query(query)
        self.assertIsNone(response.get("errors"))

        data = response["data"]["synchronizationsettings_list"]
        self.assertEqual(len(data), 3)
        self.assertIn("id", data[0])
        self.assertIn("name", data[0])

    def test_query_synchronization_settings_with_all_fields(self):
        """Test GraphQL query with all available fields."""
        self.add_permissions("netbox_zabbix_sync_plugin.view_synchronizationsettings")

        instance = SynchronizationSettings.objects.first()

        query = "query { synchronizationsettings(id: " + str(instance.pk) + ") { id name created last_updated } }"

        response = self.execute_query(query)
        self.assertIsNone(response.get("errors"))

        data = response["data"]["synchronizationsettings"]
        self.assertEqual(data["id"], str(instance.pk))
        self.assertEqual(data["name"], instance.name)
        self.assertIsNotNone(data["created"])
        self.assertIsNotNone(data["last_updated"])
