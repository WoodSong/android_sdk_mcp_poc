//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.progressindicator](../index.md)/[FioriProgressIndicatorTestTags](index.md)

# FioriProgressIndicatorTestTags

class [FioriProgressIndicatorTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriProgressIndicatorTestTags](index.md) to represents the test tags for a [FioriCircularProgressIndicator](../-fiori-circular-progress-indicator.md) or [FioriLinearProgressIndicator](../-fiori-linear-progress-indicator.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the indicator semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriProgressIndicatorTestTags.TAG_INDICATOR,
useUnmergedTree = FioriProgressIndicatorTestTags.isUseUnmergedTree(FioriProgressIndicatorTestTags::progressIndicatorTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriProgressIndicatorTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.progressIndicatorTag,
useUnmergedTree = FioriProgressIndicatorTestTags.isUseUnmergedTree(FioriProgressIndicatorTestTags::progressIndicatorTag))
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

composeTestRule.onNodeWithTag(TAG_ICON, isUseUnmergedTree(FioriProgressIndicatorTestTags::stateIconTag))
.assertDrawableIdEquals(R.drawable.ic_sap_icon_accept)
```

The default instance of [FioriProgressIndicatorTestTags](index.md) was managed by [FioriProgressIndicatorTestTagsManager](../-fiori-progress-indicator-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriProgressIndicatorTestTags](index.md), to the Composition Local context [LocalFioriProgressIndicatorTestTagsManager](../-local-fiori-progress-indicator-test-tags-manager.md) For example,

```kotlin
val newTags = FioriProgressIndicatorTestTags.Builder().set(FioriProgressIndicatorTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriProgressIndicatorTestTagsManager provides FioriProgressIndicatorTestTagsManager(newTags)) {
  // Composable Fiori Progress Indicator component here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriProgressIndicatorTestTagsManager](../-fiori-progress-indicator-test-tags-manager/index.md) |
| [LocalFioriProgressIndicatorTestTagsManager](../-local-fiori-progress-indicator-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriProgressIndicatorTestTags](index.md)&gt; <br>Builder class for constructing [FioriProgressIndicatorTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [errorIconTag](error-icon-tag.md) | [JVM]<br>val [errorIconTag](error-icon-tag.md): String<br>the test tag for an Icon component represent the error state. The default value is [TAG_ERROR_ICON](-companion/-t-a-g_-e-r-r-o-r_-i-c-o-n.md) |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [messageTag](message-tag.md) | [JVM]<br>val [messageTag](message-tag.md): String<br>the test tag for a Text component represent the message. The default value is [TAG_MESSAGE](-companion/-t-a-g_-m-e-s-s-a-g-e.md) |
| [progressIndicatorTag](progress-indicator-tag.md) | [JVM]<br>val [progressIndicatorTag](progress-indicator-tag.md): String<br>the test tag for a CircularProgressIndicator component or a LinearProgressIndicator component used in internally. The default value is [TAG_INDICATOR](-companion/-t-a-g_-i-n-d-i-c-a-t-o-r.md). |
| [successIconTag](success-icon-tag.md) | [JVM]<br>val [successIconTag](success-icon-tag.md): String<br>the test tag for an Icon component represent the success state. The default value is [TAG_SUCCESS_ICON](-companion/-t-a-g_-s-u-c-c-e-s-s_-i-c-o-n.md) |
