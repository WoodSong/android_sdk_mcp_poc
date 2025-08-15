//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](../index.md)/[FioriNavigationBarTestTags](index.md)

# FioriNavigationBarTestTags

class [FioriNavigationBarTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriNavigationBar](../-fiori-navigation-bar.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriNavigationBarTestTags.TAG_BAR,
useUnmergedTree = FioriNavigationBarTestTags.isUseUnmergedTree(FioriNavigationBarTestTags::barTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriNavigationBarTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.barTag,
useUnmergedTree = FioriNavigationBarTestTags.isUseUnmergedTree(FioriNavigationBarTestTags::barTag))
```

The default instance of [FioriNavigationBarTestTags](index.md) was managed by [FioriNavigationBarTestTagsManager](../-fiori-navigation-bar-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriNavigationBarTestTags](index.md), to the Composition Local context [LocalFioriNavigationBarTestTagsManager](../-local-fiori-navigation-bar-test-tags-manager.md) For example,

```kotlin
val newTags = FioriNavigationBarTestTags.Builder().set(FioriNavigationBarTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriNavigationBarTestTagsManager provides FioriNavigationBarTestTagsManager(newTags)) {
  // Composable Fiori Navigation bar here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriNavigationBarTestTagsManager](../-fiori-navigation-bar-test-tags-manager/index.md) |
| [LocalFioriNavigationBarTestTagsManager](../-local-fiori-navigation-bar-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriNavigationBarTestTags](index.md)&gt; <br>Builder class for constructing [FioriNavigationBarTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [barItemBadgeTag](bar-item-badge-tag.md) | [JVM]<br>val [barItemBadgeTag](bar-item-badge-tag.md): String<br>the test tag for a Badge component that represents the badge for bar item when the item with [FioriNavigationItemData.hasBadge](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-item-data/has-badge.md) is true. The default value is [TAG_BAR_ITEM_BADGE](-companion/-t-a-g_-b-a-r_-i-t-e-m_-b-a-d-g-e.md).  There might have multiple nodes found with this tag according to the [FioriNavigationBarData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-bar-data/navigation-items.md) for [FioriNavigationBar](../-fiori-navigation-bar.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [barItemBadgeTextTag](bar-item-badge-text-tag.md) | [JVM]<br>val [barItemBadgeTextTag](bar-item-badge-text-tag.md): String<br>the test tag for a Text component that represents the badge text for bar item when the item has not-null badge text with [FioriNavigationItemData.hasBadge](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-item-data/has-badge.md) is true and [FioriNavigationItemData.isSmallBadge](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-item-data/is-small-badge.md) is false in [FioriNavigationBarItem](../-fiori-navigation-bar-item.md) or [FioriNavigationItemData](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-item-data/index.md). The default value is [TAG_BAR_ITEM_BADGE_TEXT](-companion/-t-a-g_-b-a-r_-i-t-e-m_-b-a-d-g-e_-t-e-x-t.md).  There might have multiple nodes found with this tag according to the [FioriNavigationBarData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-bar-data/navigation-items.md) for [FioriNavigationBar](../-fiori-navigation-bar.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [barItemIconContainerTag](bar-item-icon-container-tag.md) | [JVM]<br>val [barItemIconContainerTag](bar-item-icon-container-tag.md): String<br>the test tag for a Box component that used as the container to display the bar item icon. The default value is [TAG_BAR_ITEM_ICON_CONTAINER](-companion/-t-a-g_-b-a-r_-i-t-e-m_-i-c-o-n_-c-o-n-t-a-i-n-e-r.md). There might have multiple nodes found with this tag according to the [FioriNavigationBarData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-bar-data/navigation-items.md) for [FioriNavigationBar](../-fiori-navigation-bar.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [barItemIconTag](bar-item-icon-tag.md) | [JVM]<br>val [barItemIconTag](bar-item-icon-tag.md): String<br>the test tag for a Icon component that represents bar item icon. The default value is [TAG_BAR_ITEM_ICON](-companion/-t-a-g_-b-a-r_-i-t-e-m_-i-c-o-n.md). There might have multiple nodes found with this tag according to the [FioriNavigationBarData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-bar-data/navigation-items.md) for [FioriNavigationBar](../-fiori-navigation-bar.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [barItemLabelTag](bar-item-label-tag.md) | [JVM]<br>val [barItemLabelTag](bar-item-label-tag.md): String<br>the test tag for a Text component that represents the bar item label. The default value is [TAG_BAR_ITEM_LABEL](-companion/-t-a-g_-b-a-r_-i-t-e-m_-l-a-b-e-l.md). There might have multiple nodes found with this tag according to the [FioriNavigationBarData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-bar-data/navigation-items.md) for [FioriNavigationBar](../-fiori-navigation-bar.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [barItemTag](bar-item-tag.md) | [JVM]<br>val [barItemTag](bar-item-tag.md): String<br>the test tag for a Box component used internally as the container which is Role.Tab for each bar item. The default value is [TAG_BAR_ITEM](-companion/-t-a-g_-b-a-r_-i-t-e-m.md). There might have multiple nodes found with this tag according to the [FioriNavigationBarData.navigationItems](../../com.sap.cloud.mobile.fiori.compose.navigation.model/-fiori-navigation-bar-data/navigation-items.md) for [FioriNavigationBar](../-fiori-navigation-bar.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [barTag](bar-tag.md) | [JVM]<br>val [barTag](bar-tag.md): String<br>the test tag for a Row component used internally as the container which display the bar items in [FioriNavigationBar](../-fiori-navigation-bar.md). The default value is [TAG_BAR](-companion/-t-a-g_-b-a-r.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
