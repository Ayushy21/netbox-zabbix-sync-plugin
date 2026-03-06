"""
Test cases for NetBox Zabbix Sync Plugin models.
"""

from django.core.exceptions import ValidationError

from ..models import SynchronizationSettings
from ..testing import PluginModelTestCase
from ..testing.utils import create_tags, get_random_string


class SynchronizationSettingsTestCase(PluginModelTestCase):
    """Test SynchronizationSettings model."""

    @classmethod
    def setUpTestData(cls):
        """Set up test data for all tests."""
        # Create test instances
        SynchronizationSettings.objects.create(
            name="Test 1", remote_runner_url="http://example.com/runner1", configuration={"key": "value1"}
        )
        SynchronizationSettings.objects.create(
            name="Test 2", remote_runner_url="http://example.com/runner2", configuration={"key": "value2"}
        )
        SynchronizationSettings.objects.create(name="Test 3", configuration={"key": "value3"})

    def test_create_synchronization_settings(self):
        """Test creating a SynchronizationSettings instance."""
        name = f"Test {get_random_string(10)}"
        instance = SynchronizationSettings.objects.create(
            name=name,
            remote_runner_url="http://example.com/test",
            remote_runner_token="test-token",
            configuration={"test": "config"},
        )

        self.assertEqual(instance.name, name)
        self.assertEqual(instance.remote_runner_url, "http://example.com/test")
        self.assertEqual(instance.remote_runner_token, "test-token")
        self.assertEqual(instance.configuration, {"test": "config"})
        self.assertIsNotNone(instance.pk)

    def test_synchronization_settings_str(self):
        """Test SynchronizationSettings string representation."""
        instance = SynchronizationSettings.objects.first()
        self.assertEqual(str(instance), instance.name)

    def test_synchronization_settings_absolute_url(self):
        """Test SynchronizationSettings get_absolute_url method."""
        instance = SynchronizationSettings.objects.first()
        url = instance.get_absolute_url()

        self.assertIsNotNone(url)
        self.assertIn(str(instance.pk), url)

    def test_synchronization_settings_unique_name(self):
        """Test that SynchronizationSettings names must be unique."""
        name = "Duplicate Name"
        SynchronizationSettings.objects.create(name=name)

        with self.assertRaises(ValidationError):
            instance = SynchronizationSettings(name=name)
            instance.full_clean()

    def test_model_to_dict(self):
        """Test model_to_dict helper method."""
        instance = SynchronizationSettings.objects.first()
        data = self.model_to_dict(instance)

        self.assertIn("name", data)
        self.assertEqual(data["name"], instance.name)
        self.assertIn("id", data)

    def test_instance_equal(self):
        """Test assertInstanceEqual helper method."""
        instance = SynchronizationSettings.objects.first()

        # Should pass with matching data
        self.assertInstanceEqual(instance, {"name": instance.name, "id": instance.pk})

    def test_synchronization_settings_with_tags(self):
        """Test SynchronizationSettings with tags."""
        tags = create_tags(["important", "test"])
        instance = SynchronizationSettings.objects.first()

        instance.tags.add(*tags)
        instance.save()

        self.assertEqual(instance.tags.count(), 2)
        self.assertIn(tags[0], instance.tags.all())

    def test_bulk_create(self):
        """Test bulk creation of SynchronizationSettings instances."""
        initial_count = SynchronizationSettings.objects.count()

        instances = [SynchronizationSettings(name=f"Bulk {i}", configuration={"bulk": i}) for i in range(5)]
        SynchronizationSettings.objects.bulk_create(instances)

        self.assertEqual(SynchronizationSettings.objects.count(), initial_count + 5)

    def test_query_filter(self):
        """Test filtering SynchronizationSettings instances."""
        # Create a specific instance for filtering
        test_name = f"FilterTest {get_random_string(10)}"
        SynchronizationSettings.objects.create(name=test_name, configuration={"filter": "test"})

        # Test filter
        results = SynchronizationSettings.objects.filter(name=test_name)
        self.assertEqual(results.count(), 1)
        self.assertEqual(results.first().name, test_name)

    def test_ordering(self):
        """Test SynchronizationSettings default ordering."""
        instances = list(SynchronizationSettings.objects.all())

        # Check that instances are ordered by name
        names = [instance.name for instance in instances]
        self.assertEqual(names, sorted(names))


class SynchronizationSettingsValidationTestCase(PluginModelTestCase):
    """Test SynchronizationSettings validation."""

    def test_empty_name(self):
        """Test that empty name is not allowed."""
        with self.assertRaises(ValidationError):
            instance = SynchronizationSettings(name="")
            instance.full_clean()

    def test_name_max_length(self):
        """Test name field max length."""
        long_name = "x" * 101  # Exceeds max_length of 100

        with self.assertRaises(ValidationError):
            instance = SynchronizationSettings(name=long_name)
            instance.full_clean()
