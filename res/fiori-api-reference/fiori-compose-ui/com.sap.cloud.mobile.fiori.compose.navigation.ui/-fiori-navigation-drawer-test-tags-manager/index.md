//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](../index.md)/[FioriNavigationDrawerTestTagsManager](index.md)

# FioriNavigationDrawerTestTagsManager

class [FioriNavigationDrawerTestTagsManager](index.md)(val tags: [FioriNavigationDrawerTestTags](../-fiori-navigation-drawer-test-tags/index.md) = FioriNavigationDrawerTestTags.Builder().build())

Manages the test tags for the [FioriTabletDrawer](../-fiori-tablet-drawer.md), [FioriDismissibleNavigationDrawer](../-fiori-dismissible-navigation-drawer.md), [FioriPermanentNavigationDrawer](../-fiori-permanent-navigation-drawer.md) and [FioriModalNavigationDrawer](../-fiori-modal-navigation-drawer.md)

This class provides a centralized way to access and manage the test tags associated with the [FioriTabletDrawer](../-fiori-tablet-drawer.md), [FioriDismissibleNavigationDrawer](../-fiori-dismissible-navigation-drawer.md), [FioriPermanentNavigationDrawer](../-fiori-permanent-navigation-drawer.md) and [FioriModalNavigationDrawer](../-fiori-modal-navigation-drawer.md). It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [FioriNavigationDrawerTestTags](../-fiori-navigation-drawer-test-tags/index.md) |
| [FioriNavigationDrawerTestTags.Builder](../-fiori-navigation-drawer-test-tags/-builder/index.md) |
| [LocalFioriNavigationDrawerTestTagsManager](../-local-fiori-navigation-drawer-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [FioriNavigationDrawerTestTagsManager](-fiori-navigation-drawer-test-tags-manager.md) | [JVM]<br>constructor(tags: [FioriNavigationDrawerTestTags](../-fiori-navigation-drawer-test-tags/index.md) = FioriNavigationDrawerTestTags.Builder().build())<br>Creates a [FioriNavigationDrawerTestTagsManager](index.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [FioriNavigationDrawerTestTags](../-fiori-navigation-drawer-test-tags/index.md)<br>An instance of [FioriNavigationDrawerTestTags](../-fiori-navigation-drawer-test-tags/index.md) that holds the test tags for the [FioriTabletDrawer](../-fiori-tablet-drawer.md), [FioriDismissibleNavigationDrawer](../-fiori-dismissible-navigation-drawer.md), [FioriPermanentNavigationDrawer](../-fiori-permanent-navigation-drawer.md) and [FioriModalNavigationDrawer](../-fiori-modal-navigation-drawer.md). By default, it is initialized using the [FioriNavigationDrawerTestTags.Builder](../-fiori-navigation-drawer-test-tags/-builder/index.md). |
