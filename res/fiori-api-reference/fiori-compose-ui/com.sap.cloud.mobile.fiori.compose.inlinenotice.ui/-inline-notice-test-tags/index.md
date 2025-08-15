//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.inlinenotice.ui](../index.md)/[InlineNoticeTestTags](index.md)

# InlineNoticeTestTags

class [InlineNoticeTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for [InlineNotice](../-inline-notice.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(InlineNoticeTestTags.TAG_ICON,
useUnmergedTree = FioriTextFieldTestTags.isUseUnmergedTree(InlineNoticeTestTags::iconTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = InlineNoticeTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.iconTag,
useUnmergedTree = InlineNoticeTestTags.isUseUnmergedTree(InlineNoticeTestTags::iconTag))
```

If you are using a drawable resource for an icon or image display, the drawable resource ID can be found using the property [DrawableId](../../com.sap.cloud.mobile.fiori.compose.common/-drawable-id.md) in the configuration of the semantic node identified by the related test tag. For example,

```kotlin
fun SemanticsNodeInteraction.assertDrawableIdEquals(
    drawableResId: Int
): SemanticsNodeInteraction = assert(hasDrawableIdExactly(drawableResId))

fun hasDrawableIdExactly(drawableResId: Int): SemanticsMatcher {
    return SemanticsMatcher("miss the expected drawableId exactly $drawableResId") { node ->
        val actualDrawableId = node.config.getOrNull(DrawableId)
        actualDrawableId == drawableResId
    }
}

composeTestRule.onNodeWithTag(TAG_ICON, isUseUnmergedTree(InlineNoticeTestTags::iconTag))
.assertDrawableIdEquals(R.drawable.ic_sap_icon_accept)
```

The default instance of [InlineNoticeTestTags](index.md) was managed by [InlineNoticeTestTagsManager](../-inline-notice-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [InlineNoticeTestTags](index.md), to the Composition Local context [LocalInlineNoticeTestTagsManager](../-local-inline-notice-test-tags-manager.md) For example,

```kotlin
val newTags = InlineNoticeTestTags.Builder().set(InlineNoticeTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalInlineNoticeTestTagsManager provides InlineNoticeTestTagsManager(newTags)) {
  // Composable Inline Notice content here
}
```

#### Parameters

JVM

| | |
|---|---|
| textTag | the test tag for a Text component that represents the text message for [InlineNotice](../-inline-notice.md). The default value is [TAG_TEXT](-companion/-t-a-g_-t-e-x-t.md) |

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [InlineNoticeTestTagsManager](../-inline-notice-test-tags-manager/index.md) |
| [LocalInlineNoticeTestTagsManager](../-local-inline-notice-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[InlineNoticeTestTags](index.md)&gt; <br>Builder class for constructing [InlineNoticeTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [iconTag](icon-tag.md) | [JVM]<br>val [iconTag](icon-tag.md): String<br>the test tag for an Image component that represents the icon for [InlineNotice](../-inline-notice.md). The default value is [TAG_ICON](-companion/-t-a-g_-i-c-o-n.md) |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [textTag](text-tag.md) | [JVM]<br>val [textTag](text-tag.md): String |
