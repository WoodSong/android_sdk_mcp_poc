//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.dropdownmenu](../index.md)/[FioriDropdownMenuTestTags](index.md)

# FioriDropdownMenuTestTags

class [FioriDropdownMenuTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriDropdownMenu](../-fiori-dropdown-menu.md) and [OverflowDropdownButton](../-overflow-dropdown-button.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriDropdownMenuTestTags.TAG_LABEL,
useUnmergedTree = FioriDropdownMenuTestTags.isUseUnmergedTree(FioriDropdownMenuTestTags::labelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriDropdownMenuTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.labelTag,
useUnmergedTree = FioriDropdownMenuTestTags.isUseUnmergedTree(FioriDropdownMenuTestTags::labelTag))
```

The default instance of [FioriDropdownMenuTestTags](index.md) was managed by [FioriDropdownMenuTestTagsManager](../-fiori-dropdown-menu-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriDropdownMenuTestTags](index.md), to the Composition Local context [LocalFioriDropdownMenuTestTagsManager](../-local-fiori-dropdown-menu-test-tags-manager.md) For example,

```kotlin
val newTags = FioriDropdownMenuTestTags.Builder().set(FioriDropdownMenuTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriDropdownMenuTestTagsManager provides FioriDropdownMenuTestTagsManager(newTags)) {
  // Composable Fiori Switch content here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriDropdownMenuTestTagsManager](../-fiori-dropdown-menu-test-tags-manager/index.md) |
| [LocalFioriDropdownMenuTestTagsManager](../-local-fiori-dropdown-menu-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriDropdownMenuTestTags](index.md)&gt; <br>Builder class for constructing [FioriDropdownMenuTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [dropdownMenuTag](dropdown-menu-tag.md) | [JVM]<br>val [dropdownMenuTag](dropdown-menu-tag.md): String<br>the test tag for a DropdownMenu component used internally. The default value is [TAG_DROPDOWN_MENU](-companion/-t-a-g_-d-r-o-p-d-o-w-n_-m-e-n-u.md). This value will be overridden if you specify a different test tag using the Modifier for [FioriDropdownMenu](../-fiori-dropdown-menu.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [itemLeadingIconTag](item-leading-icon-tag.md) | [JVM]<br>val [itemLeadingIconTag](item-leading-icon-tag.md): String<br>the test tag for an Icon component that represents the leading icon. The default value is [TAG_MENU_ITEM_LEADING_ICON](-companion/-t-a-g_-m-e-n-u_-i-t-e-m_-l-e-a-d-i-n-g_-i-c-o-n.md).  There might have multiple nodes found with this tag according to the menu items for [FioriDropdownMenu](../-fiori-dropdown-menu.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [itemTag](item-tag.md) | [JVM]<br>val [itemTag](item-tag.md): String<br>the test tag for a DropdownMenuItem component used internally to display the menu items and leading, trailing icon. The default value is [TAG_MENU_ITEM](-companion/-t-a-g_-m-e-n-u_-i-t-e-m.md). There might have multiple nodes found with this tag according to the menu items for [FioriDropdownMenu](../-fiori-dropdown-menu.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [itemTextTag](item-text-tag.md) | [JVM]<br>val [itemTextTag](item-text-tag.md): String<br>The test tag for a Text component that represents the menu item text. The default value is [TAG_MENU_ITEM_TEXT](-companion/-t-a-g_-m-e-n-u_-i-t-e-m_-t-e-x-t.md). There might have multiple nodes found with this tag according to the menu items for [FioriDropdownMenu](../-fiori-dropdown-menu.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [itemTrailingIconTag](item-trailing-icon-tag.md) | [JVM]<br>val [itemTrailingIconTag](item-trailing-icon-tag.md): String<br>the test tag for an Icon component that represents the trailing icon. The default value is [TAG_MENU_ITEM_TRAILING_ICON](-companion/-t-a-g_-m-e-n-u_-i-t-e-m_-t-r-a-i-l-i-n-g_-i-c-o-n.md).  There might have multiple nodes found with this tag according to the menu items for [FioriDropdownMenu](../-fiori-dropdown-menu.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [itemTrailingTextTag](item-trailing-text-tag.md) | [JVM]<br>val [itemTrailingTextTag](item-trailing-text-tag.md): String<br>the test tag for a Text component that represents the trailing text. The default value is [TAG_MENU_ITEM_TRAILING_TEXT](-companion/-t-a-g_-m-e-n-u_-i-t-e-m_-t-r-a-i-l-i-n-g_-t-e-x-t.md).  There might have multiple nodes found with this tag according to the menu items for [FioriDropdownMenu](../-fiori-dropdown-menu.md). So, the method 'onAllNodesWithTag' should be used to find semantic nodes. |
| [overflowButtonTags](overflow-button-tags.md) | [JVM]<br>val [overflowButtonTags](overflow-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a overflow button with [OverflowDropdownButton](../-overflow-dropdown-button.md). The The default identifier is [ID_OVERFLOW_BTN](-companion/-i-d_-o-v-e-r-f-l-o-w_-b-t-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
