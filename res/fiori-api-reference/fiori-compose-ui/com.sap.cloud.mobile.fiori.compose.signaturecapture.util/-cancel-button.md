//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.signaturecapture.util](index.md)/[CancelButton](-cancel-button.md)

# CancelButton

[JVM]\

@Composable

fun [CancelButton](-cancel-button.md)(onClick: () -&gt; Unit, modifier: Modifier = Modifier, buttonText: String = stringResource(id = R.string.signature_capture_inline_cancel))

A cancel button intended to cancel the signature and reset the [SignatureCaptureInlineState](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-inline-state/index.md) to [SignatureCaptureInlineState.ScrimPresent](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-inline-state/-scrim-present/index.md) in order to clear the signature and show the scrim overlay.

The [SignatureCaptureTestTags](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| onClick | called when clicked |
| modifier |
| buttonText | the button's text |
