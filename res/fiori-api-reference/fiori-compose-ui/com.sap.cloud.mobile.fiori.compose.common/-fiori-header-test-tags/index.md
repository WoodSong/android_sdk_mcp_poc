//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../index.md)/[FioriHeaderTestTags](index.md)

# FioriHeaderTestTags

class [FioriHeaderTestTags](index.md) : [FioriBaseTestTags](../-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../-fiori-base-test-tags/index.md) to represents the test tags for a [FioriHeader](../-fiori-header.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriHeaderTestTags.TAG_TEXT,
useUnmergedTree = FioriHeaderTestTags.isUseUnmergedTree(FioriHeaderTestTags::textTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriHeaderTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.textTag,
useUnmergedTree = FioriHeaderTestTags.isUseUnmergedTree(FioriHeaderTestTags::textTag))
```

The default instance of [FioriHeaderTestTags](index.md) was managed by [FioriHeaderTestTagsManager](../-fiori-header-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriHeaderTestTags](index.md), to the Composition Local context [LocalFioriHeaderTestTagsManager](../-local-fiori-header-test-tags-manager.md) For example,

```kotlin
val newTags = FioriHeaderTestTags.Builder().set(FioriHeaderTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriHeaderTestTagsManager provides FioriHeaderTestTagsManager(newTags)) {
  // Composable Fiori header here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../-fiori-base-test-tags/index.md) |
| [FioriHeaderTestTagsManager](../-fiori-header-test-tags-manager/index.md) |
| [LocalFioriHeaderTestTagsManager](../-local-fiori-header-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../-fiori-test-tags-builder/index.md)&lt;[FioriHeaderTestTags](index.md)&gt; <br>Builder class for constructing [FioriHeaderTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [buttonTags](button-tags.md) | [JVM]<br>val [buttonTags](button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) for a [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) or [FioriStandardIconButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-standard-icon-button.md) component that represents the header button in [FioriHeader](../-fiori-header.md), [FioriHeaderRegular](../-fiori-header-regular.md) and [FioriHeaderForCard](../-fiori-header-for-card.md). The default identifier for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) is [ID_BTN](-companion/-i-d_-b-t-n.md). |
| [identifier](../-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [textTag](text-tag.md) | [JVM]<br>val [textTag](text-tag.md): String<br>the test tag for a Text component that represents the header text in [FioriHeader](../-fiori-header.md), [FioriHeaderRegular](../-fiori-header-regular.md) and [FioriHeaderForCard](../-fiori-header-for-card.md). The default value is [TAG_TEXT](-companion/-t-a-g_-t-e-x-t.md). |
