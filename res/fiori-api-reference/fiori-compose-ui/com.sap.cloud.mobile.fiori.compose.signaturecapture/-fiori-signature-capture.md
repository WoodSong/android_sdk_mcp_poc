//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.signaturecapture](index.md)/[FioriSignatureCapture](-fiori-signature-capture.md)

# FioriSignatureCapture

[JVM]\

@Composable

fun [FioriSignatureCapture](-fiori-signature-capture.md)(onDismissRequest: () -&gt; Unit, modifier: Modifier = Modifier, topAppBarTitle: String = stringResource(id = R.string.signature), properties: DialogProperties = DialogProperties(dismissOnBackPress = true, dismissOnClickOutside = true, usePlatformDefaultWidth = false), signatureBitmap: Bitmap? = null, bitmapMode: SignatureCaptureFormCell.BitmapMode = BitmapMode.REGULAR_WITH_WATERMARK_XMARK_UNDERLINE, dateTimeFormatter: DateFormat = DateFormat.getDateInstance(DEFAULT, Locale.getDefault()), sectionHeader: @Composable() -&gt; Unit = {}, watermarkText: String? = null, onSubmit: (SignatureInfo?) -&gt; Unit = {}, showLineGuidance: Boolean = true, showXMark: Boolean = true, elevation: Dp = 6.dp, colors: [SignatureCaptureColors](-signature-capture-colors/index.md) = SignatureCaptureDefaults.colors(), styles: [SignatureCaptureStyles](-signature-capture-styles/index.md) = SignatureCaptureDefaults.styles(), saveButtonText: String = stringResource(id = R.string.signature_capture_inline_save), clearButtonText: String = stringResource(id = R.string.signature_capture_inline_clear))

A dialog containing a [SignatureCapture](-signature-capture.md) displaying an x-mark and an underline for user guidance. By default, the dialog is full-screen in compact screen sizes.

The value returned when user submits their signature is a SignatureInfo object containing a bitmap of the signature along with other metadata such as date/time, SVG representation of the signature, and the reason for signing.

Using BitmapMode, the developer can control what kind of bitmap is returned in SignatureInfo. By default, the user's locale date and time format will be used to show the date and time value in the watermark (which is only visible in the output bitmap). The watermark displays the watermark text (usually a reason for signing) and a date/time provided by DateFormat.

This is a stateful composable, that is: [SignatureCaptureState](-signature-capture-state/index.md) is handled internally by this composable and not not by the application. If control of state is needed, see the stateless composable [SignatureCapture](-signature-capture.md).

The [SignatureCaptureTestTags](-signature-capture-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| onDismissRequest | called when the dialog is dismissed |
| modifier | modifier for the dialog content (nested inside a Column), the width and height of the dialog can be changed here |
| topAppBarTitle | text displayed in the dialog's TopAppBar |
| properties |
| signatureBitmap | used to repopulate the signature (usually from a configuration change) |
| bitmapMode | the bitmap output format, see BitmapMode |
| dateTimeFormatter |
| sectionHeader | an optional section header, usually nested in a Row |
| watermarkText | the watermark that is displayed in the output Bitmap |
| onSubmit | called when the user submits their signature |
| showLineGuidance | true if line guidance should be displayed, false otherwise |
| showXMark | true if x-mark should be displayed, false otherwise |
| colors | the [SignatureCaptureColors](-signature-capture-colors/index.md) to use in the SignatureCapture |
| styles | the [SignatureCaptureStyles](-signature-capture-styles/index.md) to use in the SignatureCapture |
