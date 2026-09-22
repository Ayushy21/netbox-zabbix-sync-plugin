# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.5.0] - 2026-09-22

### Release Summary
Minor release restoring compatibility with current NetBox releases. No plugin code changes were required — the codebase did not use any of the APIs removed or changed in NetBox 4.6/4.7 (hierarchical/ltree models, `Service.protocol`/`ports`, the `querystring` template tag, `registry['models']`, `DEFAULT_ACTION_PERMISSIONS`, etc.). This release simply raises the declared compatibility ceiling and verifies it in CI.

### Changed
- Raised `max_version` from `4.5.99` to `4.7.99` in the plugin config to allow installation on NetBox 4.6 and 4.7
- CI now runs integration tests against both NetBox v4.5.5 (minimum supported) and v4.7.1 (latest) to guard the full supported range
- Bumped the `netbox-types` dev dependency to `>=4.6.5` for accurate type stubs
- Added a `Framework :: Django :: 6.0` classifier alongside the existing `5.1` one, since NetBox 4.6 upgraded its underlying Django version

## [0.1.0] - 2026-03-06

### Release Summary
Initial release of NetBox Zabbix Sync Plugin. This is a **minor** release introducing basic functionality for managing netbox_zabbix_sync resources in NetBox.

### Added
- Initial plugin structure with Netbox_Zabbix_Sync model
- Basic CRUD operations through NetBox UI
- Change logging and journaling support
- Custom fields and tags support
- REST API endpoints for programmatic access
- GraphQL support for flexible queries
- Comprehensive test suite
- Documentation with MkDocs

### Fixed
- N/A (initial release)

### Changed
- N/A (initial release)

### Deprecated
- N/A (initial release)

### Removed
- N/A (initial release)

### Security
- N/A (initial release)

---

## Release Notes Template for Future Versions

When creating a new release, use this template:

```markdown
## [X.Y.Z] - YYYY-MM-DD

### Release Summary
Brief narrative summary describing the release type (major/minor/patch) and key highlights.

### **Breaking Changes**
<!-- Only include this section if there are breaking changes -->
- **[#issue]** Description of breaking change and migration path
- Link to detailed migration guide if needed

### Added
- New features and capabilities

### Fixed
- Bug fixes with issue references

### Changed
- Changes to existing functionality

### Deprecated
- Features marked for future removal

### Removed
- Features that have been removed

### Security
- Security improvements and fixes
```

---

**Best Practice**: For clear release communication, ensure each release includes:
1. Narrative summary characterizing the release type (major/minor/patch)
2. Clear indicators for bugs, features, or enhancements
3. Bold "Breaking Changes" header when applicable with migration guidance
4. Detailed changelog with issue references
