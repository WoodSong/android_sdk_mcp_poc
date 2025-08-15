//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.slider.ui](../index.md)/[FioriSliderTestTags](index.md)

# FioriSliderTestTags

class [FioriSliderTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a Fiori Slider component.

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriSliderTestTags.TAG_LABEL,
useUnmergedTree = FioriSliderTestTags.isUseUnmergedTree(FioriSliderTestTags::labelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriSliderTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.labelTag,
useUnmergedTree = FioriSliderTestTags.isUseUnmergedTree(FioriSliderTestTags::labelTag))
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

The default instance of [FioriSliderTestTags](index.md) was managed by [LocalFioriSliderTestTagsManager](../-local-fiori-slider-test-tags-manager.md). You can initialize a new instance of [FioriSliderTestTags](index.md) with [FioriSliderTestTagsManager](../-fiori-slider-test-tags-manager/index.md) for Fiori Slider component For example,

```kotlin
val newTags = FioriSliderTestTags.Builder().set(FioriSliderTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriSliderTestTagsManager provides FioriSliderTestTagsManager(newTags)) {
  // Composable Fiori Slider content here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriSliderTestTagsManager](../-fiori-slider-test-tags-manager/index.md) |
| [LocalFioriSliderTestTagsManager](../-local-fiori-slider-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriSliderTestTags](index.md)&gt; <br>Builder class for constructing [FioriSliderTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [errorIconTag](error-icon-tag.md) | [JVM]<br>val [errorIconTag](error-icon-tag.md): String<br>the test tag for an Icon component, if slider is in error state with 'isError' was true. The default value is [TAG_ERROR_ICON](-companion/-t-a-g_-e-r-r-o-r_-i-c-o-n.md). |
| [errorMessageTag](error-message-tag.md) | [JVM]<br>val [errorMessageTag](error-message-tag.md): String<br>the test tag for a Text component that represents the error message text, if slider is in error state with 'isError' was true' and non-empty 'errorMessage'. The default value is [TAG_ERROR_MSG](-companion/-t-a-g_-e-r-r-o-r_-m-s-g.md) |
| [helperTextTag](helper-text-tag.md) | [JVM]<br>val [helperTextTag](helper-text-tag.md): String<br>the test tag for a Text component that represents helper text, if 'helperText' of slider is non-empty. The default value is [TAG_HELPER_TEXT](-companion/-t-a-g_-h-e-l-p-e-r_-t-e-x-t.md) |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [inlineNoticeTags](inline-notice-tags.md) | [JVM]<br>val [inlineNoticeTags](inline-notice-tags.md): [InlineNoticeTestTags](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-test-tags/index.md)<br>the default identifier for a [InlineNoticeTestTags](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-test-tags/index.md) used for a [InlineNotice](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice.md). The default value is [ID_INLINE_NOTICE](-companion/-i-d_-i-n-l-i-n-e_-n-o-t-i-c-e.md) |
| [labelTag](label-tag.md) | [JVM]<br>val [labelTag](label-tag.md): String<br>the test tag for a Text component that represents the label. The default value is [TAG_LABEL](-companion/-t-a-g_-l-a-b-e-l.md). |
| [leadingComponentTag](leading-component-tag.md) | [JVM]<br>val [leadingComponentTag](leading-component-tag.md): String<br>the test tag for leading component. A Text component for [FioriSlider](../-fiori-slider.md) or [FioriEditableSlider](../-fiori-editable-slider.md) and an Icon component for [FioriIconSlider](../-fiori-icon-slider.md) with this tag if the 'enableStartLabel' or 'enableStartLabelIcon' was true. The default value is [TAG_LEADING_COMPONENT](-companion/-t-a-g_-l-e-a-d-i-n-g_-c-o-m-p-o-n-e-n-t.md). |
| [selectedValueTag](selected-value-tag.md) | [JVM]<br>val [selectedValueTag](selected-value-tag.md): String<br>the test tag for a Text component that represents the selected slider value text. The default value is [TAG_SELECTED_VALUE](-companion/-t-a-g_-s-e-l-e-c-t-e-d_-v-a-l-u-e.md). This is only available for [FioriSlider](../-fiori-slider.md). |
| [sliderTag](slider-tag.md) | [JVM]<br>val [sliderTag](slider-tag.md): String<br>the test tag for a Slider component used internally. The default value is [TAG_SLIDER](-companion/-t-a-g_-s-l-i-d-e-r.md). |
| [trailingComponentTag](trailing-component-tag.md) | [JVM]<br>val [trailingComponentTag](trailing-component-tag.md): String<br>the test tag for trailing component. A Text component for [FioriSlider](../-fiori-slider.md) and an Icon component for [FioriIconSlider](../-fiori-icon-slider.md) if the 'enableStartLabel' or 'enableStartLabelIcon' was true with this tag.A BasicTextField component always for [FioriEditableSlider](../-fiori-editable-slider.md). The default value is [TAG_TRAILING_COMPONENT](-companion/-t-a-g_-t-r-a-i-l-i-n-g_-c-o-m-p-o-n-e-n-t.md). |
