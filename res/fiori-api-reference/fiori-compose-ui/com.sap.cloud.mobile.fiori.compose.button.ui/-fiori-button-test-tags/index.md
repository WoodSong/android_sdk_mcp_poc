//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../index.md)/[FioriButtonTestTags](index.md)

# FioriButtonTestTags

class [FioriButtonTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriButtonTestTags](index.md) to represents the test tags for a Fiori Button component.

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriButtonTestTags.TAG_LABEL,
useUnmergedTree = FioriButtonTestTags.isUseUnmergedTree(FioriButtonTestTags::labelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriButtonTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.labelTag,
useUnmergedTree = FioriButtonTestTags.isUseUnmergedTree(FioriButtonTestTags::labelTag))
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

composeTestRule.onNodeWithTag(TAG_SYMBOL, isUseUnmergedTree(FioriButtonTestTags::symbolTag))
.assertDrawableIdEquals(R.drawable.ic_sap_icon_accept)
```

The default instance of [FioriButtonTestTags](index.md) was managed by [FioriButtonTestTagsManager](../-fiori-button-test-tags-manager/index.md). You can initialize a new instance of [FioriButtonTestTags](index.md) with [FioriButtonTestTagsManager](../-fiori-button-test-tags-manager/index.md) for Fiori Button component For example,

```kotlin
val newTags = FioriButtonTestTags.Builder().set(FioriButtonTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriButtonTestTagsManager provides FioriButtonTestTagsManager(newTags)) {
  // Composable Fiori Button content here
}
```

#### See also

| |
|---|
| [FioriButtonTestTagsManager](../-fiori-button-test-tags-manager/index.md) |
| [LocalFioriButtonTestTagsManager](../-local-fiori-button-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriButtonTestTags](index.md)&gt; <br>Builder class for constructing [FioriButtonTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [buttonTag](button-tag.md) | [JVM]<br>val [buttonTag](button-tag.md): String<br>the test tag represent the button component which allow to perform click event. The default value is [TAG_BUTTON](-companion/-t-a-g_-b-u-t-t-o-n.md). This value will be overridden if you specify a different test tag using the Modifier for the Fiori Button component. |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [labelTag](label-tag.md) | [JVM]<br>val [labelTag](label-tag.md): String<br>the test tag for a Text component that represents the label. The default value is [TAG_LABEL](-companion/-t-a-g_-l-a-b-e-l.md). |
| [progressIndicatorMsgTag](progress-indicator-msg-tag.md) | [JVM]<br>val [progressIndicatorMsgTag](progress-indicator-msg-tag.md): String<br>the test tag for a Text component that represents the message for the CircularProgressIndicator. The default value is [TAG_PROGRESS_MESSAGE_TAG](-companion/-t-a-g_-p-r-o-g-r-e-s-s_-m-e-s-s-a-g-e_-t-a-g.md). |
| [progressIndicatorTag](progress-indicator-tag.md) | [JVM]<br>val [progressIndicatorTag](progress-indicator-tag.md): String<br>the test tag for a CircularProgressIndicator component used internally. The default value is [TAG_PROGRESS_INDICATOR_TAG](-companion/-t-a-g_-p-r-o-g-r-e-s-s_-i-n-d-i-c-a-t-o-r_-t-a-g.md). |
| [subFABContainerTag](sub-f-a-b-container-tag.md) | [JVM]<br>val [subFABContainerTag](sub-f-a-b-container-tag.md): String<br>the test tag for a Column component as container to hold all sub [FioriSmallFloatActionButton](../-fiori-small-float-action-button.md). The default value is [TAG_SUB_FAB_CONTAINER_TAG](-companion/-t-a-g_-s-u-b_-f-a-b_-c-o-n-t-a-i-n-e-r_-t-a-g.md). |
| [subFABTagsIdentifier](sub-f-a-b-tags-identifier.md) | [JVM]<br>val [subFABTagsIdentifier](sub-f-a-b-tags-identifier.md): String<br>the identifier for a [FioriButtonTestTags](index.md), which was for sub [FioriFloatActionButton](../-fiori-float-action-button.md). The default value is [ID_SUB_FAB](-companion/-i-d_-s-u-b_-f-a-b.md). During runtime, an index starting from zero is appended to this identifier, resulting in the creation of an instance of [FioriButtonTestTags](index.md). The parent [FioriButtonTestTags](index.md) does not retain the instances of [FioriButtonTestTags](index.md) created at runtime. However, you can still utilize the tag’s value for testing. For example, the default test tag for the label of the first sub [FioriFloatActionButton](../-fiori-float-action-button.md) can be constructed using `SUB_FAB_TAG_ID.plus("0_").plus(TAG_LABEL)`. |
| [symbolTag](symbol-tag.md) | [JVM]<br>val [symbolTag](symbol-tag.md): String<br>the test tag for an Icon component that represents the symbol. The default value is [TAG_SYMBOL](-companion/-t-a-g_-s-y-m-b-o-l.md). |
| [tooltipBoxTag](tooltip-box-tag.md) | [JVM]<br>val [tooltipBoxTag](tooltip-box-tag.md): String<br>the a test tag for the TooltipBox component, which is used internally to display the full text of a button.The default value is [TAG_TOOLTIP_BOX](-companion/-t-a-g_-t-o-o-l-t-i-p_-b-o-x.md). |
| [tooltipTag](tooltip-tag.md) | [JVM]<br>val [tooltipTag](tooltip-tag.md): String<br>the test tag for a Text component managed by TooltipBox introduced above. The tooltip only displayed when the button got long-pressing. The default value is [TAG_TOOLTIP](-companion/-t-a-g_-t-o-o-l-t-i-p.md). |
