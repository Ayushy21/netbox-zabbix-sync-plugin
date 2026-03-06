"""
Test cases for NetBox Zabbix Sync Plugin models.
"""

from django.core.exceptions import ValidationError

from ..models import Netbox_Zabbix_Sync
from ..testing import PluginModelTestCase
from ..testing.utils import create_tags, get_random_string


class Netbox_Zabbix_SyncTestCase(PluginModelTestCase):
    """Test Netbox_Zabbix_Sync model."""

    @classmethod
    def setUpTestData(cls):
        """Set up test data for all tests."""
        # Create test instances
        Netbox_Zabbix_Sync.objects.create(name='Test 1')
        Netbox_Zabbix_Sync.objects.create(name='Test 2')
        Netbox_Zabbix_Sync.objects.create(name='Test 3')

    def test_create_netboxzabbixsync(self):
        """Test creating a Netbox_Zabbix_Sync instance."""
        name = f'Test {get_random_string(10)}'
        instance = Netbox_Zabbix_Sync.objects.create(name=name)

        self.assertEqual(instance.name, name)
        self.assertIsNotNone(instance.pk)

    def test_netboxzabbixsync_str(self):
        """Test Netbox_Zabbix_Sync string representation."""
        instance = Netbox_Zabbix_Sync.objects.first()
        self.assertEqual(str(instance), instance.name)

    def test_netboxzabbixsync_absolute_url(self):
        """Test Netbox_Zabbix_Sync get_absolute_url method."""
        instance = Netbox_Zabbix_Sync.objects.first()
        url = instance.get_absolute_url()

        self.assertIsNotNone(url)
        self.assertIn(str(instance.pk), url)

    def test_netboxzabbixsync_unique_name(self):
        """Test that Netbox_Zabbix_Sync names must be unique."""
        name = 'Duplicate Name'
        Netbox_Zabbix_Sync.objects.create(name=name)

        with self.assertRaises(ValidationError):
            instance = Netbox_Zabbix_Sync(name=name)
            instance.full_clean()

    def test_model_to_dict(self):
        """Test model_to_dict helper method."""
        instance = Netbox_Zabbix_Sync.objects.first()
        data = self.model_to_dict(instance)

        self.assertIn('name', data)
        self.assertEqual(data['name'], instance.name)
        self.assertIn('id', data)

    def test_instance_equal(self):
        """Test assertInstanceEqual helper method."""
        instance = Netbox_Zabbix_Sync.objects.first()

        # Should pass with matching data
        self.assertInstanceEqual(
            instance,
            {'name': instance.name, 'id': instance.pk}
        )

    def test_netboxzabbixsync_with_tags(self):
        """Test Netbox_Zabbix_Sync with tags."""
        tags = create_tags(['important', 'test'])
        instance = Netbox_Zabbix_Sync.objects.first()

        instance.tags.add(*tags)
        instance.save()

        self.assertEqual(instance.tags.count(), 2)
        self.assertIn(tags[0], instance.tags.all())

    def test_bulk_create(self):
        """Test bulk creation of Netbox_Zabbix_Sync instances."""
        initial_count = Netbox_Zabbix_Sync.objects.count()

        instances = [
            Netbox_Zabbix_Sync(name=f'Bulk {i}')
            for i in range(5)
        ]
        Netbox_Zabbix_Sync.objects.bulk_create(instances)

        self.assertEqual(
            Netbox_Zabbix_Sync.objects.count(),
            initial_count + 5
        )

    def test_query_filter(self):
        """Test filtering Netbox_Zabbix_Sync instances."""
        # Create a specific instance for filtering
        test_name = f'FilterTest {get_random_string(10)}'
        Netbox_Zabbix_Sync.objects.create(name=test_name)

        # Test filter
        results = Netbox_Zabbix_Sync.objects.filter(name=test_name)
        self.assertEqual(results.count(), 1)
        self.assertEqual(results.first().name, test_name)

    def test_ordering(self):
        """Test Netbox_Zabbix_Sync default ordering."""
        instances = list(Netbox_Zabbix_Sync.objects.all())

        # Check that instances are ordered by name
        names = [instance.name for instance in instances]
        self.assertEqual(names, sorted(names))


class Netbox_Zabbix_SyncValidationTestCase(PluginModelTestCase):
    """Test Netbox_Zabbix_Sync validation."""

    def test_empty_name(self):
        """Test that empty name is not allowed."""
        with self.assertRaises(ValidationError):
            instance = Netbox_Zabbix_Sync(name='')
            instance.full_clean()

    def test_name_max_length(self):
        """Test name field max length."""
        long_name = 'x' * 101  # Exceeds max_length of 100

        with self.assertRaises(ValidationError):
            instance = Netbox_Zabbix_Sync(name=long_name)
            instance.full_clean()
