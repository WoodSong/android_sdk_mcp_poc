//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.signaturecapture](index.md)/[SignatureFormCell](-signature-form-cell.md)

# SignatureFormCell

[JVM]\

@Composable

fun [SignatureFormCell](-signature-form-cell.md)(onClick: () -&gt; Unit, value: String, modifier: Modifier = Modifier, key: String = stringResource(id = R.string.signature), helperText: String? = null, actionText: String = stringResource(id = R.string.add_signature), styles: [SignatureFormCellStyles](-signature-form-cell-styles/index.md) = SignatureCaptureDefaults.stylesSignatureFormCell(), colors: [SignatureCaptureColors](-signature-capture-colors/index.md) = SignatureCaptureDefaults.colors(), textStyles: [SignatureCaptureTextStyles](-signature-capture-text-styles/index.md) = SignatureCaptureDefaults.textStyles(), enabled: Boolean = true, isRequiredField: Boolean = false, isError: Boolean = false, submitted: Boolean = false)

A FormCell intended to launch a signature capture prompt, which should be launched in the onClick callback.

The [SignatureCaptureTestTags](-signature-capture-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| onClick | when clicked, it should launch [SignatureCapture](-signature-capture.md) |
| value | the text identifying what the signature is for |
| modifier |
| key | indicates that this is FormCell launches a [SignatureCapture](-signature-capture.md) |
| helperText | additional content that may help the user |
| actionText | the button text, usually &quot;Add Signature&quot; |
| styles | the [SignatureFormCellStyles](-signature-form-cell-styles/index.md) to apply to this composable |
| colors | the [SignatureCaptureColors](-signature-capture-colors/index.md) to apply to this composable |
| textStyles | the [SignatureCaptureTextStyles](-signature-capture-text-styles/index.md) to apply to this composable |
| enabled | true if this FormCell is enabled (may be interacted with), false otherwise |
| isRequiredField | true if this FormCell is a required field, false otherwise |
| isError | true if this FormCell is currently in error-state (such as the user not filling out a mandatory signature), false otherwise |
| submitted | true if the user has submitted a signature for this FormCell, false otherwise. |
