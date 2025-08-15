//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.barcode.ui](index.md)/[FioriBarcodeScannerDialog](-fiori-barcode-scanner-dialog.md)

# FioriBarcodeScannerDialog

[JVM]\

@Composable

fun [FioriBarcodeScannerDialog](-fiori-barcode-scanner-dialog.md)(displayDialog: Boolean = false, rationaleScreen: @Composable(() -&gt; Unit, () -&gt; Unit) -&gt; Unit? = null, onDismissRequest: () -&gt; Unit = {}, permissionDeniedCallback: () -&gt; Unit = {}, barcodeValidator: [BarcodeValidator](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-barcode-validator/index.md)? = null, dialogConfig: [OverlayConfig](../com.sap.cloud.mobile.fiori.compose.vision.ui/-overlay-config/index.md) = OverlayConfig.Builder().build(), hyperlink: [AssociatedHyperlink](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-associated-hyperlink/index.md) = AssociatedHyperlink.Builder().build(), barcodeConfig: [BarcodeConfig](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-barcode-config/index.md) = BarcodeConfig.Builder().build(), detectorListener: [OnMultiBarCodeDetectorListener](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-on-multi-bar-code-detector-listener/index.md))

Barcode scanner dialog is a fully designed high level composable. This composable is running as pop-up dialog. User can simply raise it up in any composable via [displayDialog](-fiori-barcode-scanner-dialog.md).<br>

Several scanning modes are supported. Developers can specify different modes via [barcodeConfig](-fiori-barcode-scanner-dialog.md)<br>

[hyperlink](-fiori-barcode-scanner-dialog.md) will be displayed in the preview. Keywords along with url set by [AssociatedHyperlink.Builder.appendKeyword](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-associated-hyperlink/-builder/append-keyword.md) and [AssociatedHyperlink.Builder.setHyperlinksForKeywords](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-associated-hyperlink/-builder/set-hyperlinks-for-keywords.md) will be highlighted. On clicking keywords, url set along with those will be opened via LocalUriHandler<br>

The detection result will be called back via [detectorListener](-fiori-barcode-scanner-dialog.md). Developer will need to implement methods to listen to the detection result. Different scanning mode will lead to result calling back in different methods

#### Parameters

JVM

| | |
|---|---|
| displayDialog | true to display dialog and false to dismiss it |
| rationaleScreen | customized rationale screen to be displayed before ask for granting permission. The first argument of the function is the granted callback that need to be invoked once user has granted permission and the second argument is the denied callback that need to be triggered if user denied granting permission. |
| onDismissRequest | Callback that will be triggered on closing the dialog |
| permissionDeniedCallback | Callback that will be triggered on denying camera permission granting |
| barcodeValidator | Validator that implemented by developer to determine what kind of barcode is valid |
| dialogConfig | Configuration to configure dialog UI composable |
| hyperlink | Hyperlink |
| barcodeConfig | Barcode config |
| detectorListener | Detector listener |
