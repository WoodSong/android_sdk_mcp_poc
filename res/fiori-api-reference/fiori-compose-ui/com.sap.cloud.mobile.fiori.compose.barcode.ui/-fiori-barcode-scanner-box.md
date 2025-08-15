//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.barcode.ui](index.md)/[FioriBarcodeScannerBox](-fiori-barcode-scanner-box.md)

# FioriBarcodeScannerBox

[JVM]\

@Composable

fun [FioriBarcodeScannerBox](-fiori-barcode-scanner-box.md)(modifier: Modifier = Modifier, rationaleScreen: @Composable(() -&gt; Unit, () -&gt; Unit) -&gt; Unit? = null, barcodeValidator: [BarcodeValidator](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-barcode-validator/index.md)? = null, overlayConfig: [OverlayConfig](../com.sap.cloud.mobile.fiori.compose.vision.ui/-overlay-config/index.md) = OverlayConfig.Builder().build(), hyperlink: [AssociatedHyperlink](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-associated-hyperlink/index.md) = AssociatedHyperlink.Builder().build(), barcodeConfig: [BarcodeConfig](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-barcode-config/index.md) = BarcodeConfig.Builder().build(), permissionDeniedCallback: () -&gt; Unit = {}, onDismissRequest: () -&gt; Unit? = null, detectorListener: [OnMultiBarCodeDetectorListener](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-on-multi-bar-code-detector-listener/index.md))

Barcode scanner wrapped with Box composable. Developer may use it as normal composable in semantic tree

#### Parameters

JVM

| | |
|---|---|
| barcodeValidator | Validator that implemented by developer to determine what kind of barcode is valid |
| rationaleScreen | customized rationale screen to be displayed before ask for granting permission. The first argument of the function is the granted callback that need to be invoked once user has granted permission and the second argument is the denied callback that need to be triggered if user denied granting permission. |
| overlayConfig | Configuration to configure overlay mask UI composable |
| hyperlink | hyperlink |
| modifier | Modifier |
| barcodeConfig | Barcode config |
| permissionDeniedCallback | Callback that will be invoked if user denies the permission granting |
| onDismissRequest | callback method to handle box dismiss. If it is set, there will be a cancel button on the top left of the scanner box, and once clicked the callback will be triggered |
| detectorListener | Detector listener |
