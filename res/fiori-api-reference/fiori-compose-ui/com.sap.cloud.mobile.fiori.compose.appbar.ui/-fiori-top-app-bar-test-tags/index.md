//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.appbar.ui](../index.md)/[FioriTopAppBarTestTags](index.md)

# FioriTopAppBarTestTags

class [FioriTopAppBarTestTags](index.md)(val identifier: String?, val titleTag: String, val subtitleTag: String, val leadingActionButtonTags: [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md), val overflowButtonTags: [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md), val dropdownMenuTag: String, val overflowActionItemTag: String, val overflowActionTextTag: String, val avatarTags: [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md), val actionIdentifier: String) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriTopAppBarTestTags](index.md) to represents the test tags for a [FioriTopAppBar](../-fiori-top-app-bar.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the title semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriTopAppBarTestTags.TAG_TITLE,
useUnmergedTree = FioriSortFilterDialogTestTags.isUseUnmergedTree(FioriTopAppBarTestTags::titleTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriTopAppBarTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.titleTag,
useUnmergedTree = FioriTopAppBarTestTags.isUseUnmergedTree(FioriTopAppBarTestTags::titleTag))
```

The default instance of [FioriTopAppBarTestTags](index.md) was managed by [FioriTopAppBarTestTagsManager](../-fiori-top-app-bar-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriTopAppBarTestTags](index.md), to the Composition Local context [LocalFioriTopAppBarTestTagsManager](../-local-fiori-top-app-bar-test-tags-manager.md) For example,

```kotlin
val newTags = FioriTopAppBarTestTags.Builder().set(FioriTopAppBarTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriTopAppBarTestTagsManager provides FioriTopAppBarTestTagsManager(newTags)) {
  // Composable Fiori Top App bar here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriTopAppBarTestTagsManager](../-fiori-top-app-bar-test-tags-manager/index.md) |
| [LocalFioriTopAppBarTestTagsManager](../-local-fiori-top-app-bar-test-tags-manager.md) |

## Constructors

| | |
|---|---|
| [FioriTopAppBarTestTags](-fiori-top-app-bar-test-tags.md) | [JVM]<br>constructor(identifier: String?, titleTag: String, subtitleTag: String, leadingActionButtonTags: [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md), overflowButtonTags: [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md), dropdownMenuTag: String, overflowActionItemTag: String, overflowActionTextTag: String, avatarTags: [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md), actionIdentifier: String) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriTopAppBarTestTags](index.md)&gt; <br>Builder class for constructing [FioriTopAppBarTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [actionIdentifier](action-identifier.md) | [JVM]<br>val [actionIdentifier](action-identifier.md): String<br>the default identifier for a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a button which was for the Top Bar action. The default value is [ID_ACTION](-companion/-i-d_-a-c-t-i-o-n.md). During runtime, an index during runtime, an index starting from zero is appended to to the identifier, resulting in the creation of an instance of [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). This [FioriTopAppBarTestTags](index.md) will NOT keep the created instance at runtime. However, you still can use the resulting test tags to find the node for testing. For example, ID_ACTION.plus(0).plus(&quot;_&quot;).plus(FioriButtonTestTags.TAG_SYMBOL) was the icon for the first action button. |
| [avatarTags](avatar-tags.md) | [JVM]<br>val [avatarTags](avatar-tags.md): [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md)<br>a [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md) used for [FioriAvatarSystem](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system.md) to display the avatar as the action icon. The default identifier was [ID_AVATAR_SYSTEM](-companion/-i-d_-a-v-a-t-a-r_-s-y-s-t-e-m.md) for this [FioriAvatarSystemTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-system-test-tags/index.md) and its child [FioriAvatarTestTags](../../com.sap.cloud.mobile.fiori.compose.avatar.ui/-fiori-avatar-test-tags/index.md). |
| [dropdownMenuTag](dropdown-menu-tag.md) | [JVM]<br>val [dropdownMenuTag](dropdown-menu-tag.md): String<br>the test tag for a DropdownMenu component that used internally to display a dropdown menu for all remaining actions which displayed in the menu as overflow actions. The default value is [TAG_DROPDOWN_MENU](-companion/-t-a-g_-d-r-o-p-d-o-w-n_-m-e-n-u.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [leadingActionButtonTags](leading-action-button-tags.md) | [JVM]<br>val [leadingActionButtonTags](leading-action-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for an icon button as the leading action. The The default identifier was [ID_LEADING_BUTTON](-companion/-i-d_-l-e-a-d-i-n-g_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). If the [LeadingAction.symbol](../../com.sap.cloud.mobile.fiori.compose.appbar.model/-leading-action/symbol.md) has not-non image, only the [FioriButtonTestTags.buttonTag](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/button-tag.md) was available and an Image component has this test tag . Otherwise, for not-non icon, the [FioriButtonTestTags.symbolTag](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/symbol-tag.md) also available for an Icon except the [FioriButtonTestTags.buttonTag](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/button-tag.md) which was for an IconButton. |
| [overflowActionItemTag](overflow-action-item-tag.md) | [JVM]<br>val [overflowActionItemTag](overflow-action-item-tag.md): String<br>the test tag for a DropdownMenuItem component used in DropdownMenu for an overflow action. The default value is [TAG_OVERFLOW_ACTION_ITEM](-companion/-t-a-g_-o-v-e-r-f-l-o-w_-a-c-t-i-o-n_-i-t-e-m.md). An index starting from zero is appended to to the identifier according to the overflow actions count. |
| [overflowActionTextTag](overflow-action-text-tag.md) | [JVM]<br>val [overflowActionTextTag](overflow-action-text-tag.md): String<br>the test tag for a Text component used in a DropdownMenuItem for a overflow action. The default value is [TAG_OVERFLOW_ACTION_TEXT](-companion/-t-a-g_-o-v-e-r-f-l-o-w_-a-c-t-i-o-n_-t-e-x-t.md). An index starting from zero is appended to to the identifier according to the overflow actions count. |
| [overflowButtonTags](overflow-button-tags.md) | [JVM]<br>val [overflowButtonTags](overflow-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for an icon button which can be clicked to open the dropdown menu to display actions which can't display in screen. The The default identifier was [ID_OVERFLOW_BUTTON](-companion/-i-d_-o-v-e-r-f-l-o-w_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [subtitleTag](subtitle-tag.md) | [JVM]<br>val [subtitleTag](subtitle-tag.md): String<br>the test tag for a Text component that represents subtitle. The default value is [TAG_SUBTITLE](-companion/-t-a-g_-s-u-b-t-i-t-l-e.md). |
| [titleTag](title-tag.md) | [JVM]<br>val [titleTag](title-tag.md): String<br>the test tag for a Text component that represents title. The default value is [TAG_TITLE](-companion/-t-a-g_-t-i-t-l-e.md). |
