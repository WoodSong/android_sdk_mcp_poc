//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.topbarmenu](../index.md)/[TopBarMenuTestTags](index.md)

# TopBarMenuTestTags

class [TopBarMenuTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [TopBarMenuTestTags](index.md) to represents the test tags for [AutoTopBarMenu](../-auto-top-bar-menu.md) or [TopBarMenu](../-top-bar-menu.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the moreButton semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(TopBarMenuTestTags.TAG_MORE_BUTTON_CELL,
useUnmergedTree = TopBarMenuTestTags.isUseUnmergedTree(TopBarMenuTestTags::moreBtnTestTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = TopBarMenuTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.moreBtnTestTag,
useUnmergedTree = TopBarMenuTestTags.isUseUnmergedTree(FioriTopAppBarTestTags::moreBtnTestTag))
```

The default instance of [TopBarMenuTestTags](index.md) was managed by [TopBarMenuTestTagsManager](../-top-bar-menu-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [TopBarMenuTestTags](index.md), to the Composition Local context [LocalTopBarMenuTestTagsManager](../-local-top-bar-menu-test-tags-manager.md) For example,

```kotlin
val newTags = TopBarMenuTestTags.Builder().set(TopBarMenuTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalTopBarMenuTestTagsManager provides TopBarMenuTestTagsManager(newTags)) {
  // Composable  TopBarMenu here
}
```

#### See also

| |
|---|
| [TopBarMenuTestTags](index.md) |
| [TopBarMenuTestTagsManager](../-top-bar-menu-test-tags-manager/index.md) |
| [LocalTopBarMenuTestTagsManager](../-local-top-bar-menu-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[TopBarMenuTestTags](index.md)&gt; <br>Builder class for constructing [TopBarMenuTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [actionIconsTestTag](action-icons-test-tag.md) | [JVM]<br>val [actionIconsTestTag](action-icons-test-tag.md): String<br>the test tag for a Icon component used in a DropdownMenuItem for a overflow action. The default value is [TAG_ACTION_ICONS_CELL](-companion/-t-a-g_-a-c-t-i-o-n_-i-c-o-n-s_-c-e-l-l.md). An index starting from zero is appended to to the identifier according to the overflow actions count. |
| [actionsTestTag](actions-test-tag.md) | [JVM]<br>val [actionsTestTag](actions-test-tag.md): String<br>the test tag for a IconButton component used in m3 TopAppBar for action. The default value is [TAG_ACTIONS_CELL](-companion/-t-a-g_-a-c-t-i-o-n-s_-c-e-l-l.md). An index starting from zero is appended to to the identifier according to the overflow actions count. |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [leadingIconTestTag](leading-icon-test-tag.md) | [JVM]<br>val [leadingIconTestTag](leading-icon-test-tag.md): String<br>the test tag for a Icon component used in a DropdownMenuItem for a overflow action leading icon. The default value was [TAG_LEADING_ICON_CELL](-companion/-t-a-g_-l-e-a-d-i-n-g_-i-c-o-n_-c-e-l-l.md). An index starting from zero is appended to to the identifier according to the overflow actions count. |
| [menuItemsTestTag](menu-items-test-tag.md) | [JVM]<br>val [menuItemsTestTag](menu-items-test-tag.md): String<br>the test tag for a DropdownMenuItem component used in DropdownMenu for an overflow action. The default value is [TAG_MENU_ITEMS_CELL](-companion/-t-a-g_-m-e-n-u_-i-t-e-m-s_-c-e-l-l.md). An index starting from zero is appended to to the identifier according to the overflow actions count. |
| [menuItemTextTestTag](menu-item-text-test-tag.md) | [JVM]<br>val [menuItemTextTestTag](menu-item-text-test-tag.md): String<br>the test tag for a Text component used in a DropdownMenuItem for a overflow action. The default value is [TAG_MENU_ITEM_TEXT_CELL](-companion/-t-a-g_-m-e-n-u_-i-t-e-m_-t-e-x-t_-c-e-l-l.md). An index starting from zero is appended to to the identifier according to the overflow actions count. |
| [menuTestTag](menu-test-tag.md) | [JVM]<br>val [menuTestTag](menu-test-tag.md): String<br>the test tag for a DropdownMenu component that used internally to display a dropdown menu for all remaining actions which displayed in the menu as overflow actions. The default value is [TAG_MENU_CELL](-companion/-t-a-g_-m-e-n-u_-c-e-l-l.md). |
| [moreBtnIconTestTag](more-btn-icon-test-tag.md) | [JVM]<br>val [moreBtnIconTestTag](more-btn-icon-test-tag.md): String<br>the test tag for a Icon component that represents more button icon. The default value is [TAG_MORE_BUTTON_ICON_CELL](-companion/-t-a-g_-m-o-r-e_-b-u-t-t-o-n_-i-c-o-n_-c-e-l-l.md). |
| [moreBtnTestTag](more-btn-test-tag.md) | [JVM]<br>val [moreBtnTestTag](more-btn-test-tag.md): String<br>the test tag for a IconButton component that represents more button. The default value is [TAG_MORE_BUTTON_CELL](-companion/-t-a-g_-m-o-r-e_-b-u-t-t-o-n_-c-e-l-l.md). |
| [trailingIconTestTag](trailing-icon-test-tag.md) | [JVM]<br>val [trailingIconTestTag](trailing-icon-test-tag.md): String<br>the test tag for a Icon component used in a DropdownMenuItem for a overflow action trailing icon. The default value is [TAG_TRAILING_ICON_CELL](-companion/-t-a-g_-t-r-a-i-l-i-n-g_-i-c-o-n_-c-e-l-l.md). An index starting from zero is appended to to the identifier according to the overflow actions count. |
