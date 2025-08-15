//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.signaturecapture](index.md)/[SignatureCapture](-signature-capture.md)

# SignatureCapture

[JVM]\

@Composable

fun [SignatureCapture](-signature-capture.md)(state: [SignatureCaptureState](-signature-capture-state/index.md), modifier: Modifier = Modifier, signatureBitmap: Bitmap? = null, bitmapMode: SignatureCaptureFormCell.BitmapMode = BitmapMode.REGULAR_WITH_WATERMARK_XMARK_UNDERLINE, dateTimeFormatter: DateFormat = DateFormat.getDateInstance(DEFAULT, Locale.getDefault()), sectionHeader: @Composable() -&gt; Unit = {}, watermarkText: String? = null, onClear: () -&gt; Unit, onSigned: () -&gt; Unit, onSubmit: (SignatureInfo?) -&gt; Unit = {}, showLineGuidance: Boolean = true, showXMark: Boolean = true, footer: @Composable() -&gt; Unit? = null, colors: [SignatureCaptureColors](-signature-capture-colors/index.md) = SignatureCaptureDefaults.colors(), styles: [SignatureCaptureStyles](-signature-capture-styles/index.md) = SignatureCaptureDefaults.styles(), clearButtonText: String = stringResource(id = R.string.signature_capture_inline_clear))

A signature capture displaying an x-mark and an underline for user guidance on drawing a signature.

The value returned when user submits their signature is a SignatureInfo object containing a bitmap of the signature along with other metadata such as date/time, SVG representation of the signature, and the reason for signing.

Using BitmapMode, the developer can control what kind of bitmap is returned in SignatureInfo. By default, the user's locale date and time format will be used to show the date and time value in the watermark (which is only visible in the output bitmap). The watermark displays the watermark text (usually a reason for signing) and a date/time provided by DateFormat.

The state of this composable depends on [SignatureCaptureState](-signature-capture-state/index.md), it is the responsibility of the caller to update state upon the callbacks onClear, onSigned, and onSubmit. For a stateful composable see [FioriSignatureCapture](-fiori-signature-capture.md).

The [SignatureCaptureTestTags](-signature-capture-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| state | the [SignatureCaptureState](-signature-capture-state/index.md) |
| modifier |
| signatureBitmap |
| bitmapMode | the bitmap output format, see BitmapMode |
| dateTimeFormatter |
| sectionHeader | an optional composable, usually nested in a Row |
| watermarkText | the watermark that is displayed in the output Bitmap |
| onClear | called when the user clears their signature |
| onSigned | called upon the initial sign, state should go into [SignatureCaptureState.Capturing](-signature-capture-state/-capturing/index.md) |
| onSubmit | called when the user submits their signature |
| showLineGuidance | true if line guidance should be displayed, false otherwise |
| showXMark | true if x-mark should be displayed, false otherwise |
| footer | a footer to be displayed (usually with a &quot;Clear Signature&quot; Button) |
| colors | the [SignatureCaptureColors](-signature-capture-colors/index.md) to use in the SignatureCapture |
| styles | the [SignatureCaptureStyles](-signature-capture-styles/index.md) to use in the SignatureCapture |
