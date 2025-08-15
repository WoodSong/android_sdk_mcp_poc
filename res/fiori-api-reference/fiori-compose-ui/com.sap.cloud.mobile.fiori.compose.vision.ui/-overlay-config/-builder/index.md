//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.vision.ui](../../index.md)/[OverlayConfig](../index.md)/[Builder](index.md)

# Builder

[JVM]\
class [Builder](index.md)

## Constructors

| | |
|---|---|
| [Builder](-builder.md) | [JVM]<br>constructor() |

## Functions

| Name | Summary |
|---|---|
| [build](build.md) | [JVM]<br>fun [build](build.md)(): [OverlayConfig](../index.md) |
| [setBoundsStroke](set-bounds-stroke.md) | [JVM]<br>fun [setBoundsStroke](set-bounds-stroke.md)(stroke: Dp): [OverlayConfig.Builder](index.md)<br>Set stroke width of rectangles tracking the barcodes |
| [setCropFraction](set-crop-fraction.md) | [JVM]<br>fun [setCropFraction](set-crop-fraction.md)(horizontalCropFraction: Float, verticalCropFraction: Float): [OverlayConfig.Builder](index.md) |
| [setFrameRadius](set-frame-radius.md) | [JVM]<br>fun [setFrameRadius](set-frame-radius.md)(radius: Dp): [OverlayConfig.Builder](index.md)<br>Overrides the radius of Region Of Interest, which is the scanning frame in center of screen. If displayMask is false, mask frame is turned off and this parameter would not work subsequently |
| [setInvalidBoundColor](set-invalid-bound-color.md) | [JVM]<br>fun [setInvalidBoundColor](set-invalid-bound-color.md)(color: Color): [OverlayConfig.Builder](index.md)<br>Set the color of bounds of rectangles tracking barcode that do not pass the validation in the implement of BarcodeValidator |
| [setValidBoundColor](set-valid-bound-color.md) | [JVM]<br>fun [setValidBoundColor](set-valid-bound-color.md)(color: Color): [OverlayConfig.Builder](index.md)<br>Set the color of bounds of rectangles tracking barcodes that pass the validation in the implement of BarcodeValidator |
| [showBounds](show-bounds.md) | [JVM]<br>fun [showBounds](show-bounds.md)(displayBounds: Boolean): [OverlayConfig.Builder](index.md)<br>Determine if to display the rectangles tracking the barcodes in preview. |
| [showMask](show-mask.md) | [JVM]<br>fun [showMask](show-mask.md)(displayMask: Boolean): [OverlayConfig.Builder](index.md)<br>Determine if to turn on Region Of Interest which in the center of screen |
