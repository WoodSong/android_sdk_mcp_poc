//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.ocr](../../index.md)/[OcrConfig](../index.md)/[Builder](index.md)/[isSupportMultiMode](is-support-multi-mode.md)

# isSupportMultiMode

[JVM]\
fun [isSupportMultiMode](is-support-multi-mode.md)(supportMultiMode: Boolean): [OcrConfig.Builder](index.md)

Once turn on multi mode, OnMultiBarCodeDetectorListener.onMultiBarcodeDetected would be called back during detection if any barcode found.

It is slightly different from [isSupportImageMode](is-support-image-mode.md) which will also callback multiple Barcode instances as a result along with the bitmap that holds those barcodes

#### Return

#### Parameters

JVM

| | |
|---|---|
| supportMultiMode | True to turn on multi mode, folse to turn off |
