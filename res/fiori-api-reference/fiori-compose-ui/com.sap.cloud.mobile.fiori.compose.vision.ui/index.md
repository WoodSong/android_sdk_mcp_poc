//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.vision.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [CameraCapabilitiesObserver](-camera-capabilities-observer/index.md) | [JVM]<br>interface [CameraCapabilitiesObserver](-camera-capabilities-observer/index.md) |
| [FlashObserver](-flash-observer/index.md) | [JVM]<br>interface [FlashObserver](-flash-observer/index.md) |
| [FlashStateOwner](-flash-state-owner/index.md) | [JVM]<br>class [FlashStateOwner](-flash-state-owner/index.md) |
| [InputImageFacade](-input-image-facade/index.md) | [JVM]<br>class [InputImageFacade](-input-image-facade/index.md) |
| [MultipleBarcodeScannerOverlayConfig](-multiple-barcode-scanner-overlay-config/index.md) | [JVM]<br>class [MultipleBarcodeScannerOverlayConfig](-multiple-barcode-scanner-overlay-config/index.md)(var horizontalCropFraction: Float = 1.0f, var verticalCropFraction: Float = 1.0f, var boundsStroke: Dp = 2.dp, selectedBoundsStroke: Dp = 8.dp) : [OverlayConfig](-overlay-config/index.md)<br>The overlay configuration used by FioriMultipleBarcodeScannerDialog. The selectedBoundsStroke is the stroke width for the selected barcode. |
| [OverlayConfig](-overlay-config/index.md) | [JVM]<br>open class [OverlayConfig](-overlay-config/index.md) |
| [ROIOwner](-r-o-i-owner/index.md) | [JVM]<br>class [ROIOwner](-r-o-i-owner/index.md) |
| [ScanningState](-scanning-state/index.md) | [JVM]<br>class [ScanningState](-scanning-state/index.md) |
| [ZoomStateOwner](-zoom-state-owner/index.md) | [JVM]<br>class [ZoomStateOwner](-zoom-state-owner/index.md) |

## Functions

| Name | Summary |
|---|---|
| [FioriScannerPreview](-fiori-scanner-preview.md) | [JVM]<br>@Composable<br>fun &lt;[T1](-fiori-scanner-preview.md), [T2](-fiori-scanner-preview.md) : [DetectorConfig](../com.sap.cloud.mobile.fiori.compose.vision/-detector-config/index.md)&gt; [FioriScannerPreview](-fiori-scanner-preview.md)(config: [T2](-fiori-scanner-preview.md), detector: [Detector](../com.sap.cloud.mobile.fiori.compose.vision/-detector/index.md)&lt;[T1](-fiori-scanner-preview.md), [T2](-fiori-scanner-preview.md)&gt;, cameraCapabilitiesCallback: [CameraCapabilitiesObserver](-camera-capabilities-observer/index.md)? = null, inputImageFacade: [InputImageFacade](-input-image-facade/index.md)? = null, roiOwner: [ROIOwner](-r-o-i-owner/index.md)? = null, flashStateOwner: [FlashStateOwner](-flash-state-owner/index.md) = FlashStateOwner(), listener: [ResultCallbackAgent](../com.sap.cloud.mobile.fiori.compose.vision/-result-callback-agent/index.md)&lt;[T1](-fiori-scanner-preview.md)&gt;, zoomStateOwner: [ZoomStateOwner](-zoom-state-owner/index.md) = ZoomStateOwner()) |
| [RequestCameraPermission](-request-camera-permission.md) | [JVM]<br>@Composable<br>fun [RequestCameraPermission](-request-camera-permission.md)(rationaleScreen: @Composable(() -&gt; Unit, () -&gt; Unit) -&gt; Unit? = null, onDimiss: () -&gt; Unit = {}, onDenied: () -&gt; Unit = {}, onPositiveDismiss: () -&gt; Unit = onDimiss, permissionGrantedCallback: () -&gt; Unit)<br>Not intent for developer using. This API is maintained only for internal ext library. |
