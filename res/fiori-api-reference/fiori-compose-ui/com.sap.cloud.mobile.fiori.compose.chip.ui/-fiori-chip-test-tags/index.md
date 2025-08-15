//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.chip.ui](../index.md)/[FioriChipTestTags](index.md)

# FioriChipTestTags

class [FioriChipTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriChip](../-fiori-chip.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriChipTestTags.TAG_LABEL,
useUnmergedTree = FioriChipTestTags.isUseUnmergedTree(FioriChipTestTags::labelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriChipTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.labelTag,
useUnmergedTree = FioriChipTestTags.isUseUnmergedTree(FioriChipTestTags::labelTag))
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

composeTestRule.onNodeWithTag(TAG_CELL_LEADING_ICON.plus(0), isUseUnmergedTree(FioriChipTestTags::cellLeadingIconTag))
.assertDrawableIdEquals(R.drawable.ic_sap_icon_accept)
```

The default instance of [FioriChipTestTags](index.md) was managed by [LocalFioriChipTestTagsManager](../-local-fiori-chip-test-tags-manager.md). You can initialize a new instance of [FioriChipTestTags](index.md) with [FioriChipTestTagsManager](../-fiori-chip-test-tags-manager/index.md) for Fiori Chip component For example,

```kotlin
val newTags = FioriChipTestTags.Builder().set(FioriChipTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriChipTestTagsManager provides FioriChipTestTagsManager(newTags)) {
  // Composable Fiori Chip content here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriChipTestTagsManager](../-fiori-chip-test-tags-manager/index.md) |
| [LocalFioriChipTestTagsManager](../-local-fiori-chip-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriChipTestTags](index.md)&gt; <br>Builder class for constructing [FioriChipTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [chipCellContainerTag](chip-cell-container-tag.md) | [JVM]<br>val [chipCellContainerTag](chip-cell-container-tag.md): String<br>the test tag for a LazyRow component used internally as container to presents all chip cell when 'singleRow' of [FioriChip](../-fiori-chip.md) is true. The default value is [TAG_CHIP_CELL_CONTAINER](-companion/-t-a-g_-c-h-i-p_-c-e-l-l_-c-o-n-t-a-i-n-e-r.md). |
| [chipCellLabelTag](chip-cell-label-tag.md) | [JVM]<br>val [chipCellLabelTag](chip-cell-label-tag.md): String<br>the test tag for a Text component that represents the label of inner chip cell. An index starting from zero will be appended to uniquely identify each cell according to the passed in data. The default value is [TAG_CHIP_CELL_LABEL](-companion/-t-a-g_-c-h-i-p_-c-e-l-l_-l-a-b-e-l.md) |
| [chipCellLeadingIconTag](chip-cell-leading-icon-tag.md) | [JVM]<br>val [chipCellLeadingIconTag](chip-cell-leading-icon-tag.md): String<br>the test tag for an Icon component that represents the leading icon of inner chip cell. An index starting from zero will be appended to uniquely identify each cell according to the passed in data. The default value is [TAG_CHIP_CELL_LEADING_ICON](-companion/-t-a-g_-c-h-i-p_-c-e-l-l_-l-e-a-d-i-n-g_-i-c-o-n.md) |
| [chipCellTag](chip-cell-tag.md) | [JVM]<br>val [chipCellTag](chip-cell-tag.md): String<br>the test tag for a FilterChip component used internally. An index starting from zero will be appended to uniquely identify each cell according to the passed in data. The default value is [TAG_CHIP_CELL](-companion/-t-a-g_-c-h-i-p_-c-e-l-l.md). For example, TAG_CELL_CHIP.plus(&quot;0&quot;) was the test tag for the first chip cell. |
| [errorIconTag](error-icon-tag.md) | [JVM]<br>val [errorIconTag](error-icon-tag.md): String<br>the test tag for an Icon component, if chip is in error state with 'isError' was true. The default value is [TAG_ERROR_ICON](-companion/-t-a-g_-e-r-r-o-r_-i-c-o-n.md). |
| [errorMessageTag](error-message-tag.md) | [JVM]<br>val [errorMessageTag](error-message-tag.md): String<br>the test tag for a Text component that represents the error message text, if chip is in error state with 'isError' was true' and non-empty 'errorMessage'. The default value is [TAG_ERROR_MSG](-companion/-t-a-g_-e-r-r-o-r_-m-s-g.md) |
| [helperTextTag](helper-text-tag.md) | [JVM]<br>val [helperTextTag](helper-text-tag.md): String<br>the test tag for a Text component that represents helper text, if 'helperText' of chip is non-empty. The default value is [TAG_HELPER_TEXT](-companion/-t-a-g_-h-e-l-p-e-r_-t-e-x-t.md) |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [inlineNoticeTags](inline-notice-tags.md) | [JVM]<br>val [inlineNoticeTags](inline-notice-tags.md): [InlineNoticeTestTags](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-test-tags/index.md)<br>the default identifier for a [InlineNoticeTestTags](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-test-tags/index.md) used for a [InlineNotice](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice.md). The default value is [ID_INLINE_NOTICE](-companion/-i-d_-i-n-l-i-n-e_-n-o-t-i-c-e.md) |
| [labelTag](label-tag.md) | [JVM]<br>val [labelTag](label-tag.md): String<br>the test tag for a Text component that represents the label. The default value is [TAG_LABEL](-companion/-t-a-g_-l-a-b-e-l.md). |
