//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.barcode.processor](../index.md)/[BarcodeValidator](index.md)/[isValid](is-valid.md)

# isValid

[JVM]\
abstract fun [isValid](is-valid.md)(barcode: String): Boolean

Developers need to implement this method themselves to rule the validation.<br>

Invalid barcodes would not be recognized in single scanning mode. If under multiple scanning mode, invalid barcodes will be rendered with OverlayConfig.invalidBoundColor

#### Return

#### Parameters

JVM

| | |
|---|---|
| barcode | Barcode |
