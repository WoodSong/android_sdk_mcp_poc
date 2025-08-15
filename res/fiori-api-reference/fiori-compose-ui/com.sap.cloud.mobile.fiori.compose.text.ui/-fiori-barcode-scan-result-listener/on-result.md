//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](../index.md)/[FioriBarcodeScanResultListener](index.md)/[onResult](on-result.md)

# onResult

[JVM]\
abstract fun [onResult](on-result.md)(barcode: String?, bluetoothScanInput: String?)

Callback method for barcode scan result

#### Parameters

JVM

| | |
|---|---|
| barcode | scan barcode result. It is a converted barcode when using bluetooth scan equipment. E,g, for GS1 Barcode |
| bluetoothScanInput | the barcode scan result for bluetooth. It didn't convert the original scan result for bluetooth scan equipment. |
