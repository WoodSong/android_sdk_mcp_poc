//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](../index.md)/[FioriTextFieldTestTags](index.md)

# FioriTextFieldTestTags

class [FioriTextFieldTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a Fiori Text Field component.

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriTextFieldTestTags.TAG_LABEL,
useUnmergedTree = FioriTextFieldTestTags.isUseUnmergedTree(FioriTextFieldTestTags::labelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriTextFieldTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.labelTag,
useUnmergedTree = FioriTextFieldTestTags.isUseUnmergedTree(FioriTextFieldTestTags::labelTag))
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

composeTestRule.onNodeWithTag(TAG_TRAILING, isUseUnmergedTree(FioriTextFieldTestTags::trailingIconTag))
.assertDrawableIdEquals(R.drawable.ic_sap_icon_accept)
```

The default instance of [FioriTextFieldTestTags](index.md) was managed by [FioriTextFieldTestTagsManager](../-fiori-text-field-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriTextFieldTestTags](index.md), to the Composition Local context [LocalFioriTextFieldTestTagsManager](../-local-fiori-text-field-test-tags-manager.md) For example,

```kotlin
val newTags = FioriTextFieldTestTags.Builder().set(FioriTextFieldTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriTextFieldTestTagsManager provides FioriTextFieldTestTagsManager(newTags)) {
  // Composable Fiori Text Field content here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriTextFieldTestTagsManager](../-fiori-text-field-test-tags-manager/index.md) |
| [LocalFioriTextFieldTestTagsManager](../-local-fiori-text-field-test-tags-manager.md) |
| [FioriSimpleTextField](../-fiori-simple-text-field.md) |
| [FioriNoteTextField](../-fiori-note-text-field.md) |
| [FioriBarcodeScannerTextField](../-fiori-barcode-scanner-text-field.md) |
| [FioriPasswordTextField](../-fiori-password-text-field.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriTextFieldTestTags](index.md)&gt; <br>Builder class for constructing [FioriTextFieldTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [containerTag](container-tag.md) | [JVM]<br>val [containerTag](container-tag.md): String<br>the test tag for a Column component used internally as the container which hold the content description of the Fiori text field. The default value is [TAG_CONTAINER](-companion/-t-a-g_-c-o-n-t-a-i-n-e-r.md). This tag will be ignored if you set a test tag on the Modifier which passed in the Fiori Text Field. |
| [errorMessageTag](error-message-tag.md) | [JVM]<br>val [errorMessageTag](error-message-tag.md): String<br>the test tag for a Text component that represents the error message text, if the component is in error state with 'isError' was true' and non-empty 'errorMessage'. The default value is [TAG_ERROR_MSG](-companion/-t-a-g_-e-r-r-o-r_-m-s-g.md) |
| [helperTextTag](helper-text-tag.md) | [JVM]<br>val [helperTextTag](helper-text-tag.md): String<br>the test tag for a Text component that represents helper text, if 'helperText' for the component is non-empty. The default value is [TAG_HELPER_TEXT](-companion/-t-a-g_-h-e-l-p-e-r_-t-e-x-t.md) |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [inlineNoticeTags](inline-notice-tags.md) | [JVM]<br>val [inlineNoticeTags](inline-notice-tags.md): [InlineNoticeTestTags](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-test-tags/index.md)<br>the default identifier for a [InlineNoticeTestTags](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice-test-tags/index.md) used for a [InlineNotice](../../com.sap.cloud.mobile.fiori.compose.inlinenotice.ui/-inline-notice.md). The default value is [ID_INLINE_NOTICE](-companion/-i-d_-i-n-l-i-n-e_-n-o-t-i-c-e.md) |
| [inputCountInfoTag](input-count-info-tag.md) | [JVM]<br>val [inputCountInfoTag](input-count-info-tag.md): String<br>the test tag for a Text component that represents the information about input character count and allowed maximum character count. The devalue value is [TAG_INPUT_COUNT](-companion/-t-a-g_-i-n-p-u-t_-c-o-u-n-t.md). |
| [labelTag](label-tag.md) | [JVM]<br>val [labelTag](label-tag.md): String<br>the test tag for a Text component that represents the label. The default value is [TAG_LABEL](-companion/-t-a-g_-l-a-b-e-l.md). |
| [landscapeInputDialogCloseButtonTags](landscape-input-dialog-close-button-tags.md) | [JVM]<br>val [landscapeInputDialogCloseButtonTags](landscape-input-dialog-close-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a fiori button which will close the full-screen input dialog for input when 'enableLandscapeInput' was true.See [FioriTextFieldDefaults.styles](../-fiori-text-field-defaults/styles.md). The The default identifier was [ID_LANDSCAPE_INPUT_DIALOG_BUTTON](-companion/-i-d_-l-a-n-d-s-c-a-p-e_-i-n-p-u-t_-d-i-a-l-o-g_-b-u-t-t-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) |
| [landscapeInputDialogTag](landscape-input-dialog-tag.md) | [JVM]<br>val [landscapeInputDialogTag](landscape-input-dialog-tag.md): String<br>the test tag for Surface component presented in a Dialog which present the full-screen input dialog for input when 'enableLandscapeInput' was true.See [FioriTextFieldDefaults.styles](../-fiori-text-field-defaults/styles.md). The default value is [TAG_LANDSCAPE_INPUT_DIALOG](-companion/-t-a-g_-l-a-n-d-s-c-a-p-e_-i-n-p-u-t_-d-i-a-l-o-g.md) |
| [landscapeInputFieldIdentifier](landscape-input-field-identifier.md) | [JVM]<br>val [landscapeInputFieldIdentifier](landscape-input-field-identifier.md): String<br>the default identifier for a [FioriTextFieldTestTags](index.md) used for a [FioriSimpleTextField](../-fiori-simple-text-field.md) or [FioriNoteTextField](../-fiori-note-text-field.md) in the full-screen input dialog for input when 'enableLandscapeInput' was true.See [FioriTextFieldDefaults.styles](../-fiori-text-field-defaults/styles.md). The default value is [ID_LANDSCAPE_INPUT_FIELD](-companion/-i-d_-l-a-n-d-s-c-a-p-e_-i-n-p-u-t_-f-i-e-l-d.md). |
| [leadingIconTag](leading-icon-tag.md) | [JVM]<br>val [leadingIconTag](leading-icon-tag.md): String<br>the test tag for an Icon component that represents the leading icon which was used in TextField. The default value is [TAG_LEADING](-companion/-t-a-g_-l-e-a-d-i-n-g.md). This is not available for [FioriNoteTextField](../-fiori-note-text-field.md). |
| [placeholderTag](placeholder-tag.md) | [JVM]<br>val [placeholderTag](placeholder-tag.md): String<br>the test tag for a Text component that represents the placeholder text which was used in TextField. The devalue value is [TAG_PLACEHOLDER](-companion/-t-a-g_-p-l-a-c-e-h-o-l-d-e-r.md). |
| [prefixTag](prefix-tag.md) | [JVM]<br>val [prefixTag](prefix-tag.md): String<br>the test tag for a Text component that represents the prefix text which was used in TextField. The devalue value is [TAG_PREFIX](-companion/-t-a-g_-p-r-e-f-i-x.md). This is not available for [FioriNoteTextField](../-fiori-note-text-field.md). |
| [suffixTag](suffix-tag.md) | [JVM]<br>val [suffixTag](suffix-tag.md): String<br>the test tag for a Text component that represents the suffix text which was used in TextField. The devalue value is [TAG_SUFFIX](-companion/-t-a-g_-s-u-f-f-i-x.md). This is not available for [FioriNoteTextField](../-fiori-note-text-field.md). |
| [textFieldTag](text-field-tag.md) | [JVM]<br>val [textFieldTag](text-field-tag.md): String<br>the test tag for a TextField component used internally. The default value is [TAG_TEXT_FIELD](-companion/-t-a-g_-t-e-x-t_-f-i-e-l-d.md). |
| [trailingIconTag](trailing-icon-tag.md) | [JVM]<br>val [trailingIconTag](trailing-icon-tag.md): String<br>the test tag for an Icon component that represents the trailing icon which was used in TextField. The default value is [TAG_TRAILING](-companion/-t-a-g_-t-r-a-i-l-i-n-g.md). |
