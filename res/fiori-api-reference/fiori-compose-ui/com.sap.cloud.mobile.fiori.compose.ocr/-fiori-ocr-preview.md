//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.ocr](index.md)/[FioriOcrPreview](-fiori-ocr-preview.md)

# FioriOcrPreview

[JVM]\

@Composable

fun [FioriOcrPreview](-fiori-ocr-preview.md)(ocrConfig: [OcrConfig](-ocr-config/index.md) = OcrConfig.Builder().build(), cameraCapabilitiesCallback: [CameraCapabilitiesObserver](../com.sap.cloud.mobile.fiori.compose.vision.ui/-camera-capabilities-observer/index.md)? = null, inputImageFacade: [InputImageFacade](../com.sap.cloud.mobile.fiori.compose.vision.ui/-input-image-facade/index.md)? = null, roiOwner: [ROIOwner](../com.sap.cloud.mobile.fiori.compose.vision.ui/-r-o-i-owner/index.md)? = null, flashStateOwner: [FlashStateOwner](../com.sap.cloud.mobile.fiori.compose.vision.ui/-flash-state-owner/index.md) = FlashStateOwner(), listener: [OnTextRecognitionListener](-on-text-recognition-listener/index.md))

OCR scanner preview. The raw preview composable for OCR scanner. Internal detections are happening here. Camera is also hold within. There is no UI interaction for this composable. External interaction should be implemented by developers themselves. We have provided [com.sap.cloud.mobile.fiori.compose.barcode.ui.BarcodeScannerDialog(barcodeDialogState = , detectorListener = )](../[root]/index.md) as default implement

#### Parameters

JVM

| | |
|---|---|
| ocrConfig | OCR config |
| cameraCapabilitiesCallback | Callback that propagate the capability and the  of camera device |
| inputImageFacade | Input image facade |
| roiOwner | Roi owner |
| flashStateOwner | Flash state owner |
| listener | Listener |
