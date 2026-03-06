"""
Search indexes for NetBox Zabbix Sync Plugin.

This module defines search indexes to make plugin models searchable in NetBox's
global search. See: https://docs.netbox.dev/en/stable/plugins/development/search/
"""

from netbox.search import SearchIndex

from .models import SynchronizationRunner, SynchronizationSettings


class SynchronizationSettingsIndex(SearchIndex):
    """
    Search index for SynchronizationSettings model.

    This enables SynchronizationSettings objects to appear in NetBox's global
    search results.
    """

    model = SynchronizationSettings

    # Fields to index for search with their weights
    # Higher weight = higher priority in search results
    #
    # Weight Guidelines:
    #   50   - Unique serialized attribute (e.g., asset_tag)
    #   60   - Unique per related object (e.g., serial)
    #   100  - Primary human identifier (e.g., name)
    #   110  - Slug fields
    #   200  - Secondary identifier
    #   300  - Highly unique descriptive text
    #   500  - Description field
    #   1000 - Custom field default
    #   2000 - Other discrete attributes
    #   5000 - Comments field
    fields = (
        ("name", 100),  # Primary identifier
        ("configuration", 2000),  # Other discrete attribute
    )

    # Optional: Fields to display in search results (not indexed, just shown)
    # These help users identify the correct result
    # Foreign key fields are automatically prefetched for efficiency
    display_attrs = ("runner",)


class SynchronizationRunnerIndex(SearchIndex):
    """
    Search index for SynchronizationRunner model.

    This enables SynchronizationRunner objects to appear in NetBox's global
    search results.
    """

    model = SynchronizationRunner

    fields = (
        ("name", 100),  # Primary identifier
        ("description", 500),  # Description field
        ("url", 200),  # Secondary identifier
    )

    display_attrs = ("url", "device")


# Register all search indexes for this plugin
# The PluginConfig will automatically load these indexes
indexes = (
    SynchronizationSettingsIndex,
    SynchronizationRunnerIndex,
)
