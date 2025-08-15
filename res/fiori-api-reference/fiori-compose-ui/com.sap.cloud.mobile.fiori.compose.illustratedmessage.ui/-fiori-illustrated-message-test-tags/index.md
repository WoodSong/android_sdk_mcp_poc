//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui](../index.md)/[FioriIllustratedMessageTestTags](index.md)

# FioriIllustratedMessageTestTags

class [FioriIllustratedMessageTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for [FioriIllustratedMessage](../-fiori-illustrated-message.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriIllustratedMessageTestTags.TAG_HEADLINE,
useUnmergedTree = FioriIllustratedMessageTestTags.isUseUnmergedTree(FioriIllustratedMessageTestTags::headlineTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriIllustratedMessageTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.headlineTag,
useUnmergedTree = FioriIllustratedMessageTestTags.isUseUnmergedTree(FioriIllustratedMessageTestTags::headlineTag))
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

composeTestRule.onNodeWithTag(TAG_IMAGE, isUseUnmergedTree(FioriIllustratedMessageTestTags::imageTag))
.assertDrawableIdEquals(R.drawable.ic_sap_icon_accept)
```

The default instance of [FioriIllustratedMessageTestTags](index.md) was managed by [FioriIllustratedMessageTestTagsManager](../-fiori-illustrated-message-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriIllustratedMessageTestTags](index.md), to the Composition Local context [LocalFioriIllustratedMessageTestTagsManager](../-local-fiori-illustrated-message-test-tags-manager.md) For example,

```kotlin
val newTags = FioriIllustratedMessageTestTags.Builder().set(FioriIllustratedMessageTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriIllustratedMessageTestTagsManager provides FioriFioriIllustratedMessageTestTagsManager(newTags)) {
  // Composable Fiori Illustrated Message here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriIllustratedMessageTestTagsManager](../-fiori-illustrated-message-test-tags-manager/index.md) |
| [LocalFioriIllustratedMessageTestTagsManager](../-local-fiori-illustrated-message-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriIllustratedMessageTestTags](index.md)&gt; <br>Builder class for constructing [FioriIllustratedMessageTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [buttonLayoutTag](button-layout-tag.md) | [JVM]<br>val [buttonLayoutTag](button-layout-tag.md): String<br>the test tag for a Column component or a Row component that represents the layout of buttons for [FioriIllustratedMessage](../-fiori-illustrated-message.md) according the [FioriIllustratedMessageData.isVerticalButtonLayout](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-fiori-illustrated-message-data/is-vertical-button-layout.md) when the [FioriIllustratedMessageData.buttonContent](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-fiori-illustrated-message-data/button-content.md) and [FioriIllustratedMessageData.button2Content](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-fiori-illustrated-message-data/button2-content.md) are NOT null. The default is [TAG_BUTTON_LAYOUT](-companion/-t-a-g_-b-u-t-t-o-n_-l-a-y-o-u-t.md) |
| [descriptionTag](description-tag.md) | [JVM]<br>val [descriptionTag](description-tag.md): String<br>the test tag for an Text component that represents the illustrated message's description. The default value is [TAG_DESCRIPTION](-companion/-t-a-g_-d-e-s-c-r-i-p-t-i-o-n.md). |
| [headlineTag](headline-tag.md) | [JVM]<br>val [headlineTag](headline-tag.md): String<br>the test tag for an Text component that represents the illustrated message's headline. The default value is [TAG_HEADLINE](-companion/-t-a-g_-h-e-a-d-l-i-n-e.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [imageTag](image-tag.md) | [JVM]<br>val [imageTag](image-tag.md): String<br>the test tag for an Image component that represents the illustrated message's image. The default value is [TAG_IMAGE](-companion/-t-a-g_-i-m-a-g-e.md). |
| [primaryButtonTags](primary-button-tags.md) | [JVM]<br>val [primaryButtonTags](primary-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a fiori button for [FioriIllustratedMessage](../-fiori-illustrated-message.md) when [FioriIllustratedMessageData.buttonContent](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-fiori-illustrated-message-data/button-content.md) is NOT null. The default identifier was [ID_PRIMARY_BTN](-companion/-i-d_-p-r-i-m-a-r-y_-b-t-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [secondaryButtonTags](secondary-button-tags.md) | [JVM]<br>val [secondaryButtonTags](secondary-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a fiori button for [FioriIllustratedMessage](../-fiori-illustrated-message.md) when [FioriIllustratedMessageData.button2Content](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.model/-fiori-illustrated-message-data/button2-content.md) is NOT null. The default identifier was [ID_SECONDARY_BTN](-companion/-i-d_-s-e-c-o-n-d-a-r-y_-b-t-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
