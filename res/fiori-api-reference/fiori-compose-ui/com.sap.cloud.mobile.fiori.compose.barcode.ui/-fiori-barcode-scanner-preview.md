//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.barcode.ui](index.md)/[FioriBarcodeScannerPreview](-fiori-barcode-scanner-preview.md)

# FioriBarcodeScannerPreview

[JVM]\

@Composable

fun [FioriBarcodeScannerPreview](-fiori-barcode-scanner-preview.md)(barcodeConfig: [BarcodeConfig](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-barcode-config/index.md) = BarcodeConfig.Builder().build(), cameraCapabilitiesCallback: [CameraCapabilitiesObserver](../com.sap.cloud.mobile.fiori.compose.vision.ui/-camera-capabilities-observer/index.md)? = null, inputImageFacade: [InputImageFacade](../com.sap.cloud.mobile.fiori.compose.vision.ui/-input-image-facade/index.md)? = null, roiOwner: [ROIOwner](../com.sap.cloud.mobile.fiori.compose.vision.ui/-r-o-i-owner/index.md)? = null, zoomStateOwner: [ZoomStateOwner](../com.sap.cloud.mobile.fiori.compose.vision.ui/-zoom-state-owner/index.md) = ZoomStateOwner(), flashStateOwner: [FlashStateOwner](../com.sap.cloud.mobile.fiori.compose.vision.ui/-flash-state-owner/index.md) = FlashStateOwner(), listener: [OnMultiBarCodeDetectorListener](../com.sap.cloud.mobile.fiori.compose.barcode.processor/-on-multi-bar-code-detector-listener/index.md))

Barcode scanner preview. The raw preview composable for barcode scanner. Internal detections are happening here. Camera is also hold within. There is no UI interaction for this composable. External interaction should be implemented by developers themselves. We have provided [com.sap.cloud.mobile.fiori.compose.barcode.ui.BarcodeScannerDialog(barcodeDialogState = , detectorListener = )](../[root]/index.md) as default implement

#### Parameters

JVM

| | |
|---|---|
| barcodeConfig | Barcode config |
| cameraCapabilitiesCallback | Callback that propagate the capability and the  of camera device |
| inputImageFacade | Input image facade |
| roiOwner | Roi owner |
| flashStateOwner | Flash state owner |
| listener | Listener |
