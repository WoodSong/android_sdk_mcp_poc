//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.ocr](index.md)/[FioriOcrScannerBox](-fiori-ocr-scanner-box.md)

# FioriOcrScannerBox

[JVM]\

@Composable

fun [FioriOcrScannerBox](-fiori-ocr-scanner-box.md)(modifier: Modifier = Modifier, rationaleScreen: @Composable(() -&gt; Unit, () -&gt; Unit) -&gt; Unit? = null, ocrConfig: [OcrConfig](-ocr-config/index.md) = OcrConfig.Builder().build(), overlayConfig: [OverlayConfig](../com.sap.cloud.mobile.fiori.compose.vision.ui/-overlay-config/index.md) = OverlayConfig.Builder().build(), hyperlink: [AssociatedHyperlink](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-associated-hyperlink/index.md) = AssociatedHyperlink.Builder().build(), permissionDeniedCallback: () -&gt; Unit = {}, onDismissRequest: () -&gt; Unit? = null, detectorListener: [OnTextRecognitionListener](-on-text-recognition-listener/index.md))
