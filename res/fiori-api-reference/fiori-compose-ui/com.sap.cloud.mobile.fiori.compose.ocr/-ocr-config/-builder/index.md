//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.ocr](../../index.md)/[OcrConfig](../index.md)/[Builder](index.md)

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
| [build](build.md) | [JVM]<br>fun [build](build.md)(): [OcrConfig](../index.md) |
| [isSupportImageMode](is-support-image-mode.md) | [JVM]<br>fun [isSupportImageMode](is-support-image-mode.md)(supportImageMode: Boolean): [OcrConfig.Builder](index.md)<br>Once turn on image mode, OnMultiBarCodeDetectorListener.onMultiBarcodeCaptured would be called back during detection. |
| [isSupportMultiMode](is-support-multi-mode.md) | [JVM]<br>fun [isSupportMultiMode](is-support-multi-mode.md)(supportMultiMode: Boolean): [OcrConfig.Builder](index.md)<br>Once turn on multi mode, OnMultiBarCodeDetectorListener.onMultiBarcodeDetected would be called back during detection if any barcode found. |
| [setAutoFocus](set-auto-focus.md) | [JVM]<br>fun [setAutoFocus](set-auto-focus.md)(isAutoFocus: Boolean): [OcrConfig.Builder](index.md)<br>Determine if to turn on AF or not. It could not work if AF is not supported. |
| [setLensFacing](set-lens-facing.md) | [JVM]<br>fun [setLensFacing](set-lens-facing.md)(facing: [LensFacing](../../-lens-facing/index.md)): [OcrConfig.Builder](index.md) |
| [setScanInterval](set-scan-interval.md) | [JVM]<br>fun [setScanInterval](set-scan-interval.md)(scanInterval: Long): [OcrConfig.Builder](index.md)<br>Set scan interval in milliseconds. As detection performance could varies on different devices. Not to make the detection queue too busy. set the proper under different condition |
