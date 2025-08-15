//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.barcode.ui](index.md)/[FioriMultipleBarcodeScannerDialog](-fiori-multiple-barcode-scanner-dialog.md)

# FioriMultipleBarcodeScannerDialog

[JVM]\

@Composable

fun [FioriMultipleBarcodeScannerDialog](-fiori-multiple-barcode-scanner-dialog.md)(title: String = &quot;&quot;, errorMessage: (String) -&gt; String = { &quot;&quot; }, displayDialog: Boolean = false, barcodeValidator: [BarcodeValidator](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-barcode-validator/index.md)? = null, rationaleScreen: @Composable(() -&gt; Unit, () -&gt; Unit) -&gt; Unit? = null, overlayConfig: [MultipleBarcodeScannerOverlayConfig](../com.sap.cloud.mobile.fiori.compose.vision.ui/-multiple-barcode-scanner-overlay-config/index.md) = MultipleBarcodeScannerOverlayConfig(), barcodeConfig: [MultipleBarcodeConfig](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-multiple-barcode-config/index.md) = MultipleBarcodeConfig.Builder().build(), permissionDeniedCallback: () -&gt; Unit = {}, onDismissRequest: () -&gt; Unit = {}, invalidBarcodePopup: @ComposableBoxScope.(String?) -&gt; Unit? = null, detectorListener: [OnMultiBarCodeDetectorListener](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-on-multi-bar-code-detector-listener/index.md))

This is a scanner designed for scanning multiple barcodes. It will provide interactive methods to choose the barcode users want.

#### Parameters

JVM

| | |
|---|---|
| title | The title displayed on the top bar of the dialog. |
| errorMessage | This is a callback that will be triggered when the scanned barcode is recognized as a invalid barcode by [BarcodeValidator](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-barcode-validator/index.md). The parameter of the callback is the string value of the invalid barcode. The returning shall be the expected error message that will be displayed when invalid barcode is scanned. When it returns a empty string, the error message will not be popped up in case. |
| displayDialog | An indicator indicates whether the scanner dialog shall be displayed. |
| barcodeValidator | Validator that implemented by developer to determine what kind of barcode is valid |
| rationaleScreen | customized rationale screen to be displayed before ask for granting permission. The first argument of the function is the granted callback that need to be invoked once user has granted permission and the second argument is the denied callback that need to be triggered if user denied granting permission. |
| overlayConfig | Configuration to configure overlay mask UI composable |
| barcodeConfig | Barcode config |
| permissionDeniedCallback | Callback that will be invoked if user denies the permission granting |
| onDismissRequest | callback method to handle box dismiss. If it is set, there will be a cancel button on the top left of the scanner box, and once clicked the callback will be triggered |
| invalidBarcodePopup | This is a composable function that can be rendered on screen when the invalid barcode is selected. When this parameter is set to a non-null function, the [errorMessage](-fiori-multiple-barcode-scanner-dialog.md) parameter will not take effect. |
| detectorListener | Detector listener |
