//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.signaturecapture](../index.md)/[SignatureCaptureTestTags](index.md)

# SignatureCaptureTestTags

class [SignatureCaptureTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [SignatureCapture](../-signature-capture.md), [FioriSignatureCapture](../-fiori-signature-capture.md), [SignatureFormCell](../-signature-form-cell.md) and [FioriSignatureCaptureInline](../-fiori-signature-capture-inline.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(SignatureCaptureTestTags.TAG_FORM_CELL_KEY,
useUnmergedTree = SignatureCaptureTestTags.isUseUnmergedTree(SignatureCaptureTestTags::formCellKeyTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = SignatureCaptureTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.formCellKeyTag,
useUnmergedTree = SignatureCaptureTestTags.isUseUnmergedTree(SignatureCaptureTestTags::formCellKeyTag))
```

The default instance of [SignatureCaptureTestTags](index.md) was managed by [SignatureCaptureTestTagsManager](../-signature-capture-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [SignatureCaptureTestTags](index.md), to the Composition Local context [LocalSignatureCaptureTestTagsManager](../-local-signature-capture-test-tags-manager.md) For example,

```kotlin
val newTags = SignatureCaptureTestTags.Builder().set(SignatureCaptureTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalSignatureCaptureTestTagsManager provides SignatureCaptureTestTagsManager(newTags)) {
  // Composable signature content here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [SignatureCaptureTestTagsManager](../-signature-capture-test-tags-manager/index.md) |
| [LocalSignatureCaptureTestTagsManager](../-local-signature-capture-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[SignatureCaptureTestTags](index.md)&gt; <br>Builder class for constructing [SignatureCaptureTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [cancelButtonTags](cancel-button-tags.md) | [JVM]<br>val [cancelButtonTags](cancel-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) in [CancelButton](../../com.sap.cloud.mobile.fiori.compose.signaturecapture.util/-cancel-button.md). The The default identifier was [ID_CANCEL_BTN](-companion/-i-d_-c-a-n-c-e-l_-b-t-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [clearButtonTags](clear-button-tags.md) | [JVM]<br>val [clearButtonTags](clear-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) as the primary button with [FooterWithClearButton](../../com.sap.cloud.mobile.fiori.compose.signaturecapture.util/-footer-with-clear-button.md) or a [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) as the secondary button with [FooterWithClearAndSaveButton](../../com.sap.cloud.mobile.fiori.compose.signaturecapture.util/-footer-with-clear-and-save-button.md). The The default identifier was [ID_CLEAR_BTN](-companion/-i-d_-c-l-e-a-r_-b-t-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [closeButtonTags](close-button-tags.md) | [JVM]<br>val [closeButtonTags](close-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a IconButton as the navigation button in TopAppBar with [FioriSignatureCapture](../-fiori-signature-capture.md). The The default identifier was [ID_CLOSE_BTN](-companion/-i-d_-c-l-o-s-e_-b-t-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [formCellActionButtonTags](form-cell-action-button-tags.md) | [JVM]<br>val [formCellActionButtonTags](form-cell-action-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) as action button in [SignatureFormCell](../-signature-form-cell.md). The The default identifier was [ID_FORM_CELL_ACTION](-companion/-i-d_-f-o-r-m_-c-e-l-l_-a-c-t-i-o-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [formCellHelperIconTag](form-cell-helper-icon-tag.md) | [JVM]<br>val [formCellHelperIconTag](form-cell-helper-icon-tag.md): String<br>the test tag for a Icon component that represents the error icon for [SignatureFormCell](../-signature-form-cell.md) or indicator icon in [SignatureCaptureInline](../-signature-capture-inline.md). The default value is [TAG_FORM_CELL_HELPER_ICON](-companion/-t-a-g_-f-o-r-m_-c-e-l-l_-h-e-l-p-e-r_-i-c-o-n.md). |
| [formCellHelperTag](form-cell-helper-tag.md) | [JVM]<br>val [formCellHelperTag](form-cell-helper-tag.md): String<br>the test tag for a Text component that represents the helper text for [SignatureFormCell](../-signature-form-cell.md) or indicator text in [SignatureCaptureInline](../-signature-capture-inline.md). The default value is [TAG_FORM_CELL_HELPER](-companion/-t-a-g_-f-o-r-m_-c-e-l-l_-h-e-l-p-e-r.md). |
| [formCellKeyTag](form-cell-key-tag.md) | [JVM]<br>val [formCellKeyTag](form-cell-key-tag.md): String<br>the test tag for a Text component that represents the key for [SignatureFormCell](../-signature-form-cell.md). The default value is [TAG_FORM_CELL_KEY](-companion/-t-a-g_-f-o-r-m_-c-e-l-l_-k-e-y.md). |
| [formCellValueTag](form-cell-value-tag.md) | [JVM]<br>val [formCellValueTag](form-cell-value-tag.md): String<br>the test tag for a Text component that represents the value for [SignatureFormCell](../-signature-form-cell.md). The default value is [TAG_FORM_CELL_VALUE](-companion/-t-a-g_-f-o-r-m_-c-e-l-l_-v-a-l-u-e.md). |
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [reenterButtonTags](reenter-button-tags.md) | [JVM]<br>val [reenterButtonTags](reenter-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a Button as the primary button with [FooterWithReenterButton](../../com.sap.cloud.mobile.fiori.compose.signaturecapture.util/-footer-with-reenter-button.md) . The The default identifier was [ID_REENTER_BTN](-companion/-i-d_-r-e-e-n-t-e-r_-b-t-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [saveButtonTags](save-button-tags.md) | [JVM]<br>val [saveButtonTags](save-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a [FioriTextButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button.md) as action button in TopAppBar with [FioriSignatureCapture](../-fiori-signature-capture.md) or a [FioriFilledButton](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-filled-button.md) as the primary button in [FooterWithClearAndSaveButton](../../com.sap.cloud.mobile.fiori.compose.signaturecapture.util/-footer-with-clear-and-save-button.md). The The default identifier was [ID_SAVE_BTN](-companion/-i-d_-s-a-v-e_-b-t-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [scrimHelperTag](scrim-helper-tag.md) | [JVM]<br>val [scrimHelperTag](scrim-helper-tag.md): String<br>the test tag for a Text component that represents the helper text in [FioriSignatureCaptureInline](../-fiori-signature-capture-inline.md) with [SignatureCaptureInlineState.ScrimPresent](../-signature-capture-inline-state/-scrim-present/index.md). The default value is [TAG_SCRIM_HELPER](-companion/-t-a-g_-s-c-r-i-m_-h-e-l-p-e-r.md). |
| [scrimTag](scrim-tag.md) | [JVM]<br>val [scrimTag](scrim-tag.md): String<br>the test tag for a Box component as the container for helper text in [FioriSignatureCaptureInline](../-fiori-signature-capture-inline.md) with [SignatureCaptureInlineState.ScrimPresent](../-signature-capture-inline-state/-scrim-present/index.md). The default value is [TAG_SCRIM](-companion/-t-a-g_-s-c-r-i-m.md). |
| [sectionHeaderTag](section-header-tag.md) | [JVM]<br>val [sectionHeaderTag](section-header-tag.md): String<br>The test tag for a Text component that represents section header with [HeaderText](../../com.sap.cloud.mobile.fiori.compose.signaturecapture.util/-header-text.md).The default value is [TAG_SECTION_HEADER](-companion/-t-a-g_-s-e-c-t-i-o-n_-h-e-a-d-e-r.md). |
| [signatureAreaTag](signature-area-tag.md) | [JVM]<br>val [signatureAreaTag](signature-area-tag.md): String<br>the test tag for a Box component used as the container for signature view in [SignatureCapture](../-signature-capture.md) or [SignatureCaptureInline](../-signature-capture-inline.md). The default value is [TAG_SIGNATURE_AREA](-companion/-t-a-g_-s-i-g-n-a-t-u-r-e_-a-r-e-a.md) |
| [signatureViewTag](signature-view-tag.md) | [JVM]<br>val [signatureViewTag](signature-view-tag.md): String<br>the test tag for a AndroidView component used in [SignatureCapture](../-signature-capture.md) or [SignatureCaptureInline](../-signature-capture-inline.md). The default value is [TAG_SIGNATURE_VIEW](-companion/-t-a-g_-s-i-g-n-a-t-u-r-e_-v-i-e-w.md). |
