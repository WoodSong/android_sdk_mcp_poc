//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.dialog](../index.md)/[FioriAlertDialogTestTags](index.md)

# FioriAlertDialogTestTags

class [FioriAlertDialogTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriAlertDialogTestTags](index.md) to represents the test tags for a Fiori Alert Dialog component.

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Title semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriAlertDialogTestTags.TAG_TITLE,
useUnmergedTree = FioriAlertDialogTestTags.isUseUnmergedTree(FioriAlertDialogTestTags::titleTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriAlertDialogTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.titleTag,
useUnmergedTree = FioriAlertDialogTestTags.isUseUnmergedTree(FioriAlertDialogTestTags::titleTag))
```

The default instance of [FioriAlertDialogTestTags](index.md) was managed by [FioriAlertDialogTestTagsManager](../-fiori-alert-dialog-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriAlertDialogTestTags](index.md), to the Composition Local context [LocalFioriAlertDialogTestTagsManager](../-local-fiori-alert-dialog-test-tags-manager.md) For example,

```kotlin
val newTags = FioriAlertDialogTestTags.Builder().set(FioriAlertDialogTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriAlertDialogTestTagsManager provides FioriAlertDialogTestTags(newTags)) {
  // Composable Fiori Alert Dialog content here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriAlertDialogTestTagsManager](../-fiori-alert-dialog-test-tags-manager/index.md) |
| [LocalFioriAlertDialogTestTagsManager](../-local-fiori-alert-dialog-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriAlertDialogTestTags](index.md)&gt; <br>Builder class for constructing [FioriAlertDialogTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [confirmButtonTags](confirm-button-tags.md) | [JVM]<br>val [confirmButtonTags](confirm-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>the instance of [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for confirm button. By default, the [ID_CONFIRM_BUTTON](-companion/-i-d_-c-o-n-f-i-r-m_-b-u-t-t-o-n.md) was the identifier of the [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for confirm button. |
| [descriptionTag](description-tag.md) | [JVM]<br>val [descriptionTag](description-tag.md): String<br>the test tag for the description text of the dialog.See Text. The The default value is [TAG_DESC](-companion/-t-a-g_-d-e-s-c.md). |
| [dialogTag](dialog-tag.md) | [JVM]<br>val [dialogTag](dialog-tag.md): String<br>The test tag for the AlertDialog component. The default value is [TAG_DIALOG](-companion/-t-a-g_-d-i-a-l-o-g.md). It will be override if a Modifier with test tag passed in FioriAlertDialog. |
| [dismissButtonTags](dismiss-button-tags.md) | [JVM]<br>val [dismissButtonTags](dismiss-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>the instance of [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for dismiss button. By default, the [ID_DISMISS_BUTTON](-companion/-i-d_-d-i-s-m-i-s-s_-b-u-t-t-o-n.md) was the identifier of the [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for confirm button. |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [titleTag](title-tag.md) | [JVM]<br>val [titleTag](title-tag.md): String<br>the test tag for the title text of the dialog.See Text. The The default value is [TAG_TITLE](-companion/-t-a-g_-t-i-t-l-e.md). |
