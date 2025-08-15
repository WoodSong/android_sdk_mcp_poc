//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.signaturecapture.util](index.md)/[HeaderText](-header-text.md)

# HeaderText

[JVM]\

@Composable

fun [HeaderText](-header-text.md)(modifier: Modifier = Modifier, text: String = stringResource(id = R.string.signature), color: Color = SignatureCaptureDefaults.colors().sectionHeaderTextColor().value, textStyle: TextStyle = SignatureCaptureDefaults.textStyles().sectionHeaderTextStyle().value, styles: [SignatureCaptureStyles](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-styles/index.md) = SignatureCaptureDefaults.styles(), requiredIndicatorColor: Color = SignatureCaptureDefaults.colors().sectionHeaderTextColor().value)

The text displayed in the header, usually &quot;Signature&quot; or the reason for signing. If the text ends with an asterisk (*), it will be displayed with the color [requiredIndicatorColor](-header-text.md).

The [SignatureCaptureTestTags](../com.sap.cloud.mobile.fiori.compose.signaturecapture/-signature-capture-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | optional Modifier |
| text | the text to display |
| color | the Color to apply to the text |
| textStyle | the TextStyle to apply to the text |
| styles | includes the dimensional paddings to apply |
