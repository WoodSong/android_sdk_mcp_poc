//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.signaturecapture.util](index.md)/[FooterWithReenterButton](-footer-with-reenter-button.md)

# FooterWithReenterButton

[JVM]\

@Composable

fun [FooterWithReenterButton](-footer-with-reenter-button.md)(onClick: () -&gt; Unit, modifier: Modifier = Modifier, primaryButtonText: String = stringResource(id = R.string.signature_capture_inline_reenter), elevation: Dp = 0.dp, focusRequester: FocusRequester = FocusRequester.Default)

An out of the box footer (intended for [SignatureCaptureInline](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-inline.md)).

The [SignatureCaptureTestTags](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| onClick | called when the re-enter button is clicked |
| modifier | -     @param onSubmit called when the footer's submit button is clicked |
| primaryButtonText | the text for the re-enter button button |
| elevation | elevation to be applied to the footer |
