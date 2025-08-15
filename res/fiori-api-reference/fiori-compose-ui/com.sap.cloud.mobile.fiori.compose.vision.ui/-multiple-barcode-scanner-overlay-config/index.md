//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.vision.ui](../index.md)/[MultipleBarcodeScannerOverlayConfig](index.md)

# MultipleBarcodeScannerOverlayConfig

class [MultipleBarcodeScannerOverlayConfig](index.md)(var horizontalCropFraction: Float = 1.0f, var verticalCropFraction: Float = 1.0f, var boundsStroke: Dp = 2.dp, selectedBoundsStroke: Dp = 8.dp) : [OverlayConfig](../-overlay-config/index.md)

The overlay configuration used by FioriMultipleBarcodeScannerDialog. The selectedBoundsStroke is the stroke width for the selected barcode.

#### Parameters

JVM

| | |
|---|---|
| horizontalCropFraction | The normalized width of ROI. |
| verticalCropFraction | The normalized height of ROI. |
| boundsStroke | The width of bound of recognized barcodes. |
| selectedBoundsStroke | The width of the bounds of selected barcodes. |

## Constructors

| | |
|---|---|
| [MultipleBarcodeScannerOverlayConfig](-multiple-barcode-scanner-overlay-config.md) | [JVM]<br>constructor(horizontalCropFraction: Float = 1.0f, verticalCropFraction: Float = 1.0f, boundsStroke: Dp = 2.dp, selectedBoundsStroke: Dp = 8.dp) |

## Properties

| Name | Summary |
|---|---|
| [boundsStroke](../-overlay-config/bounds-stroke.md) | [JVM]<br>var [boundsStroke](../-overlay-config/bounds-stroke.md): Dp |
| [displayBounds](../-overlay-config/display-bounds.md) | [JVM]<br>var [displayBounds](../-overlay-config/display-bounds.md): Boolean |
| [displayMask](../-overlay-config/display-mask.md) | [JVM]<br>var [displayMask](../-overlay-config/display-mask.md): Boolean |
| [enableEdgeBar](../-overlay-config/enable-edge-bar.md) | [JVM]<br>val [enableEdgeBar](../-overlay-config/enable-edge-bar.md): Boolean = false |
| [frameRadius](../-overlay-config/frame-radius.md) | [JVM]<br>val [frameRadius](../-overlay-config/frame-radius.md): Dp |
| [horizontalCropFraction](../-overlay-config/horizontal-crop-fraction.md) | [JVM]<br>var [horizontalCropFraction](../-overlay-config/horizontal-crop-fraction.md): Float |
| [invalidBoundColor](../-overlay-config/invalid-bound-color.md) | [JVM]<br>var [invalidBoundColor](../-overlay-config/invalid-bound-color.md): Color |
| [validBoundColor](../-overlay-config/valid-bound-color.md) | [JVM]<br>var [validBoundColor](../-overlay-config/valid-bound-color.md): Color |
| [verticalCropFraction](../-overlay-config/vertical-crop-fraction.md) | [JVM]<br>var [verticalCropFraction](../-overlay-config/vertical-crop-fraction.md): Float |
