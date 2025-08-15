//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.signaturecapture.util](index.md)/[FooterWithClearAndSaveButton](-footer-with-clear-and-save-button.md)

# FooterWithClearAndSaveButton

[JVM]\

@Composable

fun [FooterWithClearAndSaveButton](-footer-with-clear-and-save-button.md)(state: [SignatureCaptureInlineState](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-inline-state/index.md), onSubmit: () -&gt; Unit, onClear: () -&gt; Unit, modifier: Modifier = Modifier, primaryButtonText: String = stringResource(id = R.string.signature_capture_inline_save), secondaryButtonText: String = stringResource(id = R.string.signature_capture_inline_clear), elevation: Dp = 0.dp)

An out of the box footer (intended for [SignatureCaptureInline](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-inline.md)) that is displayed when the state is either [SignatureCaptureInlineState.ScrimPresent](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-inline-state/-scrim-present/index.md), [SignatureCaptureInlineState.ReadyToCapture](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-inline-state/-ready-to-capture/index.md), or [SignatureCaptureInlineState.Capturing](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-inline-state/-capturing/index.md).

The [SignatureCaptureTestTags](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| state | the [SignatureCaptureInlineState](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-inline-state/index.md) |
| onSubmit | called when the footer's submit button is clicked |
| onClear | called when the footer's clear button is clicked |
| modifier |
| primaryButtonText | the text for the submit button |
| secondaryButtonText | the text for the clear button |
| elevation | elevation to be applied to the footer |
