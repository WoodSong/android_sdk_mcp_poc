//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.signaturecapture](index.md)/[SignatureCaptureInline](-signature-capture-inline.md)

# SignatureCaptureInline

[JVM]\

@Composable

fun [SignatureCaptureInline](-signature-capture-inline.md)(modifier: Modifier = Modifier, signatureBitmap: Bitmap? = null, state: [SignatureCaptureInlineState](-signature-capture-inline-state/index.md) = SignatureCaptureInlineState.ScrimPresent, bitmapMode: SignatureCaptureFormCell.BitmapMode = BitmapMode.REGULAR_WITH_WATERMARK_XMARK_UNDERLINE, dateTimeFormatter: DateFormat = DateFormat.getDateInstance(DEFAULT, Locale.getDefault()), watermarkText: String? = null, onScrimDismiss: () -&gt; Unit = {}, onSigned: () -&gt; Unit = {}, onSubmit: (SignatureInfo?) -&gt; Unit? = {}, onClear: () -&gt; Unit = {}, onCancel: () -&gt; Unit = {}, onReenter: () -&gt; Unit = {}, sectionHeaderText: @Composable() -&gt; Unit? = null, topActionButton: @Composable() -&gt; Unit? = null, helperText: String = stringResource(id = R.string.signature_capture_inline_helper), footerBeforeSubmit: @Composable() -&gt; Unit? = null, footerAfterSubmit: @Composable() -&gt; Unit? = null, showLineGuidance: Boolean = true, showXMark: Boolean = true, colors: [SignatureCaptureColors](-signature-capture-colors/index.md) = SignatureCaptureDefaults.colors(), styles: [SignatureCaptureStyles](-signature-capture-styles/index.md) = SignatureCaptureDefaults.stylesInline(), indicatorText: String = stringResource(R.string.signature_capture_inline_please_sign), indicatorIcon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = FioriIcon(resId = R.drawable.ic_sap_icon_status_circle_outlined, contentDescription = stringResource(id = R.string.text_input_error_icon_desc)), isError: Boolean = false, showHelperRegardlessOfNoError: Boolean = false)

An inline signature capture that is scroll-friendly and displays an x-mark and an underline for user guidance. Out of the box, there is a scrim overlay and a helper text prompting the user to 'tap to start signing'. Once the user taps the scrim, the scrim will disappear allowing the user to draw a signature. The user can then clear or save the signature (buttons provided in the footer). Upon saving a signature, the footer is swapped with another footer containing a 'reenter signature' button.

The value returned when user submits their signature is a SignatureInfo object containing a bitmap of the signature along with other metadata such as date/time, SVG representation of the signature, and the reason for signing.

Using BitmapMode, the developer can control what kind of bitmap is returned in SignatureInfo. By default, the user's locale date and time format will be used to show the date and time value in the watermark (which is only visible in the output bitmap). The watermark displays the watermark text (usually a reason for signing) and a date/time provided by DateFormat.

This is a stateless composable, the state of this composable depends on [SignatureCaptureState](-signature-capture-state/index.md). It is the responsibility of the caller to update state upon the callbacks onScrimDismiss, onSigned, onSubmit, onClear, and onReenter. For a stateless composable see [FioriSignatureCaptureInline](-fiori-signature-capture-inline.md).

The [SignatureCaptureTestTags](-signature-capture-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| |
|---|
| modifier |
| signatureBitmap | will only be set if InlineState is [SignatureCaptureInlineState.Submitted](-signature-capture-inline-state/-submitted/index.md). |
| state | the [SignatureCaptureInlineState](-signature-capture-inline-state/index.md) |
| bitmapMode | the bitmap output format |
| dateTimeFormatter |
| watermarkText | the watermark that is only displayed in the output Bitmap |
| onScrimDismiss | called when the scrim is tapped, state should go into [SignatureCaptureInlineState.ReadyToCapture](-signature-capture-inline-state/-ready-to-capture/index.md) |
| onSigned | called upon the initial sign, state should go into [SignatureCaptureInlineState.Capturing](-signature-capture-inline-state/-capturing/index.md) |
| onSubmit | called when the user submits their signature (usually a submit button), state should go into [SignatureCaptureInlineState.Submitted](-signature-capture-inline-state/-submitted/index.md) |
| onClear | called when the user clears their signature (before submitting), state should go into [SignatureCaptureInlineState.ReadyToCapture](-signature-capture-inline-state/-ready-to-capture/index.md) |
| onCancel | called when the user cancels their signature, state should go into [SignatureCaptureInlineState.ScrimPresent](-signature-capture-inline-state/-scrim-present/index.md) |
| onReenter | called when the user clicks &quot;Re-Enter Signature&quot;, state should go into [SignatureCaptureInlineState.ReadyToCapture](-signature-capture-inline-state/-ready-to-capture/index.md) |
| sectionHeaderText | a composable containing a header text |
| topActionButton | a composable displayed at the top-end corner of the component after the     scrim has been tapped. If providing a custom cancel button, then the     onClick callback should set the state to [SignatureCaptureInlineState.ScrimPresent](-signature-capture-inline-state/-scrim-present/index.md). |
| helperText | the helper text that is displayed at the center of the scrim, indicating the user should &quot;Tap to Sign&quot; |
| footerBeforeSubmit | a footer to be displayed before the user submits |
| footerAfterSubmit | a footer to be displayed after the user submits |
| showLineGuidance | true if line guidance should be displayed, false otherwise |
| showXMark | true if x-mark should be displayed, false otherwise |
| colors | the [SignatureCaptureColors](-signature-capture-colors/index.md) to use in the SignatureCaptureInline |
| styles | the [SignatureCaptureStyles](-signature-capture-styles/index.md) to use in the SignatureCaptureInline |
| indicatorText | the text to display above the footer and under the underline guidance, typically used as a required indicator |
| indicatorIcon | the icon to display to the start of the helper text, typically used as a required indicator |
| isError | true if the field is in an error state, false otherwise |
| showHelperRegardlessOfNoError | true if the helper text should be shown regardless of the error state, false otherwise |
