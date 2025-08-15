//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](../index.md)/[FioriNavigationRailTestTags](index.md)

# FioriNavigationRailTestTags

class [FioriNavigationRailTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriNavigationRail](../-fiori-navigation-rail.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriNavigationRailTestTags.TAG_RAIL,
useUnmergedTree = FioriNavigationRailTestTags.isUseUnmergedTree(FioriNavigationRailTestTags::railTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriNavigationRailTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.railTag,
useUnmergedTree = FioriNavigationRailTestTags.isUseUnmergedTree(FioriNavigationRailTestTags::railTag))
```

The default instance of [FioriNavigationRailTestTags](index.md) was managed by [FioriNavigationRailTestTagsManager](../-fiori-navigation-rail-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriNavigationRailTestTags](index.md), to the Composition Local context [LocalFioriNavigationRailTestTagsManager](../-local-fiori-navigation-rail-test-tags-manager.md) For example,

```kotlin
val newTags = FioriNavigationRailTestTags.Builder().set(FioriNavigationRailTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriNavigationRailTestTagsManager provides FioriNavigationRailTestTagsManager(newTags)) {
  // Composable Fiori Navigation Tail here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriNavigationRailTestTagsManager](../-fiori-navigation-rail-test-tags-manager/index.md) |
| [LocalFioriNavigationRailTestTagsManager](../-local-fiori-navigation-rail-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriNavigationRailTestTags](index.md)&gt; <br>Builder class for constructing [FioriNavigationRailTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [railItemBadgeTag](rail-item-badge-tag.md) | [JVM]<br>val [railItemBadgeTag](rail-item-badge-tag.md): String<br>the test tag for a Badge component that represents the badge for item when the item with [FioriNavigationItemData.hasBadge](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-item-data/has-badge.md) is true. The default value is [TAG_RAIL_ITEM_BADGE](-companion/-t-a-g_-r-a-i-l_-i-t-e-m_-b-a-d-g-e.md).  There might have multiple nodes found with this tag according to the [FioriNavigationRailData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-rail-data/navigation-items.md) for [FioriNavigationRail](../-fiori-navigation-rail.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [railItemBadgeTextTag](rail-item-badge-text-tag.md) | [JVM]<br>val [railItemBadgeTextTag](rail-item-badge-text-tag.md): String<br>the test tag for a Text component that represents the badge text for item when the item has not-null badge text with [FioriNavigationItemData.hasBadge](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-item-data/has-badge.md) is true and [FioriNavigationItemData.isSmallBadge](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-item-data/is-small-badge.md) is false in [FioriNavigationRailItem](../-fiori-navigation-rail-item.md) or [FioriNavigationItemData](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-item-data/index.md). The default value is [TAG_RAIL_ITEM_BADGE_TEXT](-companion/-t-a-g_-r-a-i-l_-i-t-e-m_-b-a-d-g-e_-t-e-x-t.md).  There might have multiple nodes found with this tag according to the [FioriNavigationRailData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-rail-data/navigation-items.md) for [FioriNavigationRail](../-fiori-navigation-rail.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [railItemIconContainerTag](rail-item-icon-container-tag.md) | [JVM]<br>val [railItemIconContainerTag](rail-item-icon-container-tag.md): String<br>the test tag for a Box component that used as the container to display the rail item icon. The default value is [TAG_RAIL_ITEM_ICON_CONTAINER](-companion/-t-a-g_-r-a-i-l_-i-t-e-m_-i-c-o-n_-c-o-n-t-a-i-n-e-r.md). There might have multiple nodes found with this tag according to the [FioriNavigationRailData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-rail-data/navigation-items.md) for [FioriNavigationRail](../-fiori-navigation-rail.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [railItemIconTag](rail-item-icon-tag.md) | [JVM]<br>val [railItemIconTag](rail-item-icon-tag.md): String<br>the test tag for a Icon component that represents item icon. The default value is [TAG_RAIL_ITEM_ICON](-companion/-t-a-g_-r-a-i-l_-i-t-e-m_-i-c-o-n.md). There might have multiple nodes found with this tag according to the [FioriNavigationRailData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-rail-data/navigation-items.md) for [FioriNavigationRail](../-fiori-navigation-rail.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [railItemLabelTag](rail-item-label-tag.md) | [JVM]<br>val [railItemLabelTag](rail-item-label-tag.md): String<br>the test tag for a Text component that represents the rail item label. The default value is [TAG_RAIL_ITEM_LABEL](-companion/-t-a-g_-r-a-i-l_-i-t-e-m_-l-a-b-e-l.md). There might have multiple nodes found with this tag according to the [FioriNavigationRailData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-rail-data/navigation-items.md) for [FioriNavigationRail](../-fiori-navigation-rail.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [railItemTag](rail-item-tag.md) | [JVM]<br>val [railItemTag](rail-item-tag.md): String<br>the test tag for a Box component used internally as the container which is Role.Tab for each rail item. The default value is [TAG_RAIL_ITEM](-companion/-t-a-g_-r-a-i-l_-i-t-e-m.md). There might have multiple nodes found with this tag according to the [FioriNavigationRailData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-rail-data/navigation-items.md) for [FioriNavigationRail](../-fiori-navigation-rail.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [railTag](rail-tag.md) | [JVM]<br>val [railTag](rail-tag.md): String<br>the test tag for a Column component used internally as the container which display the rail items in [FioriNavigationRail](../-fiori-navigation-rail.md). The default value is [TAG_RAIL](-companion/-t-a-g_-r-a-i-l.md). |
