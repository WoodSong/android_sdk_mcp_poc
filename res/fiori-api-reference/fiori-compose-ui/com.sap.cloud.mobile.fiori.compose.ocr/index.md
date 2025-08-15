//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.ocr](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [LensFacing](-lens-facing/index.md) | [JVM]<br>enum [LensFacing](-lens-facing/index.md) : Enum&lt;[LensFacing](-lens-facing/index.md)&gt; |
| [OcrConfig](-ocr-config/index.md) | [JVM]<br>class [OcrConfig](-ocr-config/index.md) : [DetectorConfig](../com.sap.cloud.mobile.fiori.compose.vision/-detector-config/index.md)<br>OCR reader setting config |
| [OnTextRecognitionListener](-on-text-recognition-listener/index.md) | [JVM]<br>interface [OnTextRecognitionListener](-on-text-recognition-listener/index.md) |

## Functions

| Name | Summary |
|---|---|
| [FioriOcrPreview](-fiori-ocr-preview.md) | [JVM]<br>@Composable<br>fun [FioriOcrPreview](-fiori-ocr-preview.md)(ocrConfig: [OcrConfig](-ocr-config/index.md) = OcrConfig.Builder().build(), cameraCapabilitiesCallback: [CameraCapabilitiesObserver](../com.sap.cloud.mobile.fiori.compose.vision.ui/-camera-capabilities-observer/index.md)? = null, inputImageFacade: [InputImageFacade](../com.sap.cloud.mobile.fiori.compose.vision.ui/-input-image-facade/index.md)? = null, roiOwner: [ROIOwner](../com.sap.cloud.mobile.fiori.compose.vision.ui/-r-o-i-owner/index.md)? = null, flashStateOwner: [FlashStateOwner](../com.sap.cloud.mobile.fiori.compose.vision.ui/-flash-state-owner/index.md) = FlashStateOwner(), listener: [OnTextRecognitionListener](-on-text-recognition-listener/index.md))<br>OCR scanner preview. The raw preview composable for OCR scanner. Internal detections are happening here. Camera is also hold within. There is no UI interaction for this composable. External interaction should be implemented by developers themselves. We have provided [com.sap.cloud.mobile.fiori.compose.barcode.ui.BarcodeScannerDialog(barcodeDialogState = , detectorListener = )](../[root]/index.md) as default implement |
| [FioriOcrScannerBox](-fiori-ocr-scanner-box.md) | [JVM]<br>@Composable<br>fun [FioriOcrScannerBox](-fiori-ocr-scanner-box.md)(modifier: Modifier = Modifier, rationaleScreen: @Composable(() -&gt; Unit, () -&gt; Unit) -&gt; Unit? = null, ocrConfig: [OcrConfig](-ocr-config/index.md) = OcrConfig.Builder().build(), overlayConfig: [OverlayConfig](../com.sap.cloud.mobile.fiori.compose.vision.ui/-overlay-config/index.md) = OverlayConfig.Builder().build(), hyperlink: [AssociatedHyperlink](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-associated-hyperlink/index.md) = AssociatedHyperlink.Builder().build(), permissionDeniedCallback: () -&gt; Unit = {}, onDismissRequest: () -&gt; Unit? = null, detectorListener: [OnTextRecognitionListener](-on-text-recognition-listener/index.md)) |
| [FioriOcrScannerDialog](-fiori-ocr-scanner-dialog.md) | [JVM]<br>@Composable<br>fun [FioriOcrScannerDialog](-fiori-ocr-scanner-dialog.md)(displayDialog: Boolean = false, rationaleScreen: @Composable(() -&gt; Unit, () -&gt; Unit) -&gt; Unit? = null, onDismissRequest: () -&gt; Unit = {}, ocrConfig: [OcrConfig](-ocr-config/index.md) = OcrConfig.Builder().build(), dialogConfig: [OverlayConfig](../com.sap.cloud.mobile.fiori.compose.vision.ui/-overlay-config/index.md) = OverlayConfig.Builder().build(), hyperlink: [AssociatedHyperlink](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-associated-hyperlink/index.md) = AssociatedHyperlink.Builder().build(), detectorListener: [OnTextRecognitionListener](-on-text-recognition-listener/index.md)) |
