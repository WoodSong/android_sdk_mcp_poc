//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.barcode.processor](../index.md)/[OnMultiBarCodeDetectorListener](index.md)

# OnMultiBarCodeDetectorListener

[JVM]\
interface [OnMultiBarCodeDetectorListener](index.md)

Model for scan result.

## Functions

| Name | Summary |
|---|---|
| [onBarcodeDetected](on-barcode-detected.md) | [JVM]<br>open fun [onBarcodeDetected](on-barcode-detected.md)(barcode: Barcode)<br>open fun [~~onBarcodeDetected~~](on-barcode-detected.md)(result: String) |
| [onBarcodeNotFound](on-barcode-not-found.md) | [JVM]<br>open fun [onBarcodeNotFound](on-barcode-not-found.md)(): Boolean<br>On barcode not found. |
| [onInvalidBarcodeDetected](on-invalid-barcode-detected.md) | [JVM]<br>open fun [onInvalidBarcodeDetected](on-invalid-barcode-detected.md)(barcode: Barcode) |
| [onMultiBarcodeCaptured](on-multi-barcode-captured.md) | [JVM]<br>open fun [onMultiBarcodeCaptured](on-multi-barcode-captured.md)(barcodeBitmap: Bitmap, barcodes: List&lt;Barcode&gt;) |
| [onMultiBarcodeDetected](on-multi-barcode-detected.md) | [JVM]<br>open fun [onMultiBarcodeDetected](on-multi-barcode-detected.md)(barcodes: List&lt;Barcode&gt;) |
