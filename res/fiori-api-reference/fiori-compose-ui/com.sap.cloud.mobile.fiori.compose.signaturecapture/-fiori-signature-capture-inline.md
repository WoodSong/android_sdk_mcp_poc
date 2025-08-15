//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.signaturecapture](index.md)/[FioriSignatureCaptureInline](-fiori-signature-capture-inline.md)

# FioriSignatureCaptureInline

[JVM]\

@Composable

fun [FioriSignatureCaptureInline](-fiori-signature-capture-inline.md)(onSubmit: (SignatureInfo?) -&gt; Unit, modifier: Modifier = Modifier, sectionHeaderText: String = stringResource(id = R.string.signature), signatureBitmap: Bitmap? = null, bitmapMode: SignatureCaptureFormCell.BitmapMode = BitmapMode.REGULAR_WITH_WATERMARK_XMARK_UNDERLINE, dateTimeFormatter: DateFormat = DateFormat.getDateInstance(DEFAULT, Locale.getDefault()), watermarkText: String? = null, helperText: String = stringResource(id = R.string.signature_capture_inline_helper), showLineGuidance: Boolean = true, showXMark: Boolean = true, colors: [SignatureCaptureColors](-signature-capture-colors/index.md) = SignatureCaptureDefaults.colors(), styles: [SignatureCaptureStyles](-signature-capture-styles/index.md) = SignatureCaptureDefaults.stylesInline(), isRequiredField: Boolean = false, indicatorText: String = stringResource(R.string.signature_capture_inline_please_sign), indicatorIcon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = FioriIcon(resId = R.drawable.ic_sap_icon_status_circle_outlined, contentDescription = stringResource(id = R.string.text_input_error_icon_desc)), isError: Boolean = false, showHelperRegardlessOfNoError: Boolean = false, onCancel: () -&gt; Unit = {})

A Fiori themed [SignatureCaptureInline](-signature-capture-inline.md) that is scroll-friendly and displays an x-mark and an underline for user guidance. Out of the box, there is a scrim overlay and a helper text prompting the user to 'tap to start signing'. Once the user taps the scrim, the scrim will disappear allowing the user to draw a signature. The user can then clear or save the signature (buttons provided in the footer). Upon saving a signature, the footer is swapped with another footer containing a 'reenter signature' button.

The value returned when user submits their signature is a SignatureInfo object containing a bitmap of the signature along with other metadata such as date/time, SVG representation of the signature, and the reason for signing.

Using BitmapMode, the developer can control what kind of bitmap is returned in SignatureInfo. By default, the user's locale date and time format will be used to show the date and time value in the watermark (which is only visible in the output bitmap). The watermark displays the watermark text (usually a reason for signing) and a date/time provided by DateFormat.

This is a stateful composable, the state of this composable is handled internally using [SignatureCaptureState](-signature-capture-state/index.md) and not not by the application. If control of state is needed, see the stateless composable [SignatureCaptureInline](-signature-capture-inline.md).

#### Parameters

JVM

| | |
|---|---|
| onSubmit | called when the user submits their signature, the callback will return a SignatureInfo that     contains the bitmap and other metadata such as date and time and reason for signing. |
| modifier | A modifier will be applied to the SignaturePad object (the signing area) and not the entire component. |
| sectionHeaderText | a header displaying text, usually &quot;Signature&quot; or a reason for signing |
| signatureBitmap | used to restore the signature from a configuration change,     it will only be set if InlineState is [SignatureCaptureInlineState.Submitted](-signature-capture-inline-state/-submitted/index.md). |
| bitmapMode | the bitmap output format, see BitmapMode |
| dateTimeFormatter |
| watermarkText | the watermark that is displayed in the output Bitmap |
| helperText | the helper text that is displayed at the center of the scrim, indicating the user should &quot;Tap to Sign&quot; |
| showLineGuidance | true if line guidance should be displayed, false otherwise |
| showXMark | true if x-mark should be displayed, false otherwise |
| colors | the [SignatureCaptureColors](-signature-capture-colors/index.md) to use in the SignatureCaptureInline |
| styles | the [SignatureCaptureStyles](-signature-capture-styles/index.md) to use in the SignatureCaptureInline |
| isRequiredField | true if this field is mandatory, appending an asterisk to the [sectionHeaderText](-fiori-signature-capture-inline.md), false otherwise |
| indicatorText | the text to display above the footer and under the underline guidance, typically used as a required indicator |
| indicatorIcon | the icon to display to the start of the helper text, typically used as a required indicator |
| isError | true if the field is in an error state ([isRequiredField](-fiori-signature-capture-inline.md) also has to be true), false otherwise |
| showHelperRegardlessOfNoError | true if the helper text should be shown regardless of the error state, false otherwise |
| onCancel | called when the user cancels their signature, state should go into [SignatureCaptureInlineState.ScrimPresent](-signature-capture-inline-state/-scrim-present/index.md) |
