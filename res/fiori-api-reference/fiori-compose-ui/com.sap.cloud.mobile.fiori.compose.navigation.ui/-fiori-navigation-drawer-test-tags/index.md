//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](../index.md)/[FioriNavigationDrawerTestTags](index.md)

# FioriNavigationDrawerTestTags

class [FioriNavigationDrawerTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriTabletDrawer](../-fiori-tablet-drawer.md), [FioriDismissibleNavigationDrawer](../-fiori-dismissible-navigation-drawer.md), [FioriPermanentNavigationDrawer](../-fiori-permanent-navigation-drawer.md) and [FioriModalNavigationDrawer](../-fiori-modal-navigation-drawer.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriNavigationDrawerTestTags.TAG_DRAWER,
useUnmergedTree = FioriNavigationDrawerTestTags.isUseUnmergedTree(FioriNavigationDrawerTestTags::drawerTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriNavigationDrawerTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.drawerTag,
useUnmergedTree = FioriNavigationDrawerTestTags.isUseUnmergedTree(FioriNavigationDrawerTestTags::drawerTag))
```

The default instance of [FioriNavigationDrawerTestTags](index.md) was managed by [FioriNavigationDrawerTestTagsManager](../-fiori-navigation-drawer-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriNavigationDrawerTestTags](index.md), to the Composition Local context [LocalFioriNavigationDrawerTestTagsManager](../-local-fiori-navigation-drawer-test-tags-manager.md) For example,

```kotlin
val newTags = FioriNavigationDrawerTestTags.Builder().set(FioriNavigationDrawerTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriNavigationDrawerTestTagsManager provides FioriNavigationDrawerTestTagsManager(newTags)) {
  // Composable Fiori Navigation drawer here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriNavigationDrawerTestTagsManager](../-fiori-navigation-drawer-test-tags-manager/index.md) |
| [LocalFioriNavigationDrawerTestTagsManager](../-local-fiori-navigation-drawer-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriNavigationDrawerTestTags](index.md)&gt; <br>Builder class for constructing [FioriNavigationDrawerTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [dividerTag](divider-tag.md) | [JVM]<br>val [dividerTag](divider-tag.md): String<br>the test tag for a HorizontalDivider component that represents the divider for item with [DrawerDivider](../-drawer-divider.md). The default value is [TAG_DRAWER_DIVIDER](-companion/-t-a-g_-d-r-a-w-e-r_-d-i-v-i-d-e-r.md). This tag will be ignored if you set a test tag in the Modifier of [DrawerDivider](../-drawer-divider.md). There might have multiple nodes found with this tag according to the [FioriDrawerData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-drawer-data/navigation-items.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [drawerItemBadgeTag](drawer-item-badge-tag.md) | [JVM]<br>val [drawerItemBadgeTag](drawer-item-badge-tag.md): String<br>the test tag for a Text component that represents the badge text for item when the item has not-null badge text with [FioriNavigationItemData.hasBadge](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-item-data/has-badge.md) is true. The default value is [TAG_DRAWER_ITEM_BADGE](-companion/-t-a-g_-d-r-a-w-e-r_-i-t-e-m_-b-a-d-g-e.md). There might have multiple nodes found with this tag according to the [FioriDrawerData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-drawer-data/navigation-items.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [drawerItemIconTag](drawer-item-icon-tag.md) | [JVM]<br>val [drawerItemIconTag](drawer-item-icon-tag.md): String<br>the test tag for a Icon component that represents item icon. The default value is [TAG_DRAWER_ITEM_ICON](-companion/-t-a-g_-d-r-a-w-e-r_-i-t-e-m_-i-c-o-n.md). There might have multiple nodes found with this tag according to the [FioriDrawerData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-drawer-data/navigation-items.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [drawerItemLabelTag](drawer-item-label-tag.md) | [JVM]<br>val [drawerItemLabelTag](drawer-item-label-tag.md): String<br>the test tag for a Text component that represents the rail item label. The default value is [TAG_DRAWER_ITEM_LABEL](-companion/-t-a-g_-d-r-a-w-e-r_-i-t-e-m_-l-a-b-e-l.md). There might have multiple nodes found with this tag according to the [FioriDrawerData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-drawer-data/navigation-items.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [drawerItemTag](drawer-item-tag.md) | [JVM]<br>val [drawerItemTag](drawer-item-tag.md): String<br>the test tag for a NavigationDrawerItem component used internally as the container with Role.Button to display items in [FioriNavigationDrawerItem](../-fiori-navigation-drawer-item.md). The default value is [TAG_DRAWER_ITEM](-companion/-t-a-g_-d-r-a-w-e-r_-i-t-e-m.md). This tag will be ignored if you set a test tag in the Modifier of [FioriNavigationDrawerItem](../-fiori-navigation-drawer-item.md). There might have multiple nodes found with this tag according to the [FioriDrawerData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-drawer-data/navigation-items.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [drawerTag](drawer-tag.md) | [JVM]<br>val [drawerTag](drawer-tag.md): String<br>the test tag for a Column component used internally as the container to display profile header, header line and drawer content in [FioriPermanentNavigationDrawer](../-fiori-permanent-navigation-drawer.md), [FioriDismissibleNavigationDrawer](../-fiori-dismissible-navigation-drawer.md) and [FioriModalNavigationDrawer](../-fiori-modal-navigation-drawer.md). The default value is [TAG_DRAWER](-companion/-t-a-g_-d-r-a-w-e-r.md).This tag will be ignored if you set a test tag in the Modifier of [FioriPermanentNavigationDrawer](../-fiori-permanent-navigation-drawer.md), [FioriDismissibleNavigationDrawer](../-fiori-dismissible-navigation-drawer.md) and [FioriModalNavigationDrawer](../-fiori-modal-navigation-drawer.md). |
| [headerLineTag](header-line-tag.md) | [JVM]<br>val [headerLineTag](header-line-tag.md): String<br>the test tag for a Text component that represents the header line text with [HeadlineText](../-headline-text.md). The default value is [TAG_DRAWER_HEADLINE](-companion/-t-a-g_-d-r-a-w-e-r_-h-e-a-d-l-i-n-e.md). This tag will be ignored if you set a test tag in the Modifier of [HeadlineText](../-headline-text.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [profileHeaderDetailTag](profile-header-detail-tag.md) | [JVM]<br>val [profileHeaderDetailTag](profile-header-detail-tag.md): String<br>the test tag for a Text component that represents the name of profile header with [DetailsText](../-details-text.md). The default value is [TAG_DRAWER_PROFILE_HEADER_DETAIL](-companion/-t-a-g_-d-r-a-w-e-r_-p-r-o-f-i-l-e_-h-e-a-d-e-r_-d-e-t-a-i-l.md). This tag will be ignored if you set a test tag in the Modifier of [DetailsText](../-details-text.md). |
| [profileHeaderImageTag](profile-header-image-tag.md) | [JVM]<br>val [profileHeaderImageTag](profile-header-image-tag.md): String<br>the test tag for a Image component that represents the image of profile header with [HeaderImageThumbnail](../-header-image-thumbnail.md). The default value is [TAG_DRAWER_PROFILE_HEADER_IMAGE](-companion/-t-a-g_-d-r-a-w-e-r_-p-r-o-f-i-l-e_-h-e-a-d-e-r_-i-m-a-g-e.md). This tag will be ignored if you set a test tag in the Modifier of [HeaderImageThumbnail](../-header-image-thumbnail.md). |
| [profileHeaderNameTag](profile-header-name-tag.md) | [JVM]<br>val [profileHeaderNameTag](profile-header-name-tag.md): String<br>the test tag for a Text component that represents the name of profile header with [NameText](../-name-text.md). The default value is [TAG_DRAWER_PROFILE_HEADER_NAME](-companion/-t-a-g_-d-r-a-w-e-r_-p-r-o-f-i-l-e_-h-e-a-d-e-r_-n-a-m-e.md). This tag will be ignored if you set a test tag in the Modifier of [NameText](../-name-text.md). |
| [profileHeaderTag](profile-header-tag.md) | [JVM]<br>val [profileHeaderTag](profile-header-tag.md): String<br>the test tag for a Box component used internally as the container to display the name, image and detail for profile header with [DrawerProfileHeader](../-drawer-profile-header.md). The default value is [TAG_DRAWER_PROFILE_HEADER](-companion/-t-a-g_-d-r-a-w-e-r_-p-r-o-f-i-l-e_-h-e-a-d-e-r.md). This tag will be ignored if you set a test tag in the Modifier of [DrawerProfileHeader](../-drawer-profile-header.md). |
| [sectionHeaderTag](section-header-tag.md) | [JVM]<br>val [sectionHeaderTag](section-header-tag.md): String<br>the test tag for a Text component that represents the section header text with [SectionHeader](../-section-header.md). The default value is [TAG_DRAWER_SECTION_HEADER](-companion/-t-a-g_-d-r-a-w-e-r_-s-e-c-t-i-o-n_-h-e-a-d-e-r.md). This tag will be ignored if you set a test tag in the Modifier of [SectionHeader](../-section-header.md). There might have multiple nodes found with this tag according to the [FioriDrawerData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-drawer-data/navigation-items.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
