//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](../index.md)/[FioriBarcodeScannerManager](index.md)

# FioriBarcodeScannerManager

[JVM]\
interface [FioriBarcodeScannerManager](index.md)

Interface for barcode scanner manager. It often used for handle scan cases on special device with laser scanner.

## Properties

| Name | Summary |
|---|---|
| [alwaysUseCamera](always-use-camera.md) | [JVM]<br>abstract var [alwaysUseCamera](always-use-camera.md): Boolean<br>Return Boolean to denote if the device Camera was always used by [FioriBarcodeScannerTextField](../-fiori-barcode-scanner-text-field.md). |
| [bluetoothScanner](bluetooth-scanner.md) | [JVM]<br>abstract var [bluetoothScanner](bluetooth-scanner.md): [FioriBluetoothBarcodeScanner](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-barcode-scanner/index.md)<br>The barcode scan service for the bluetooth equipment |
| [intentOutputAction](intent-output-action.md) | [JVM]<br>abstract var [intentOutputAction](intent-output-action.md): String<br>The action string used to get the laser scan result. E,g, See 'DPR_DATA_INTENT_ACTION' property for HoneyWell Device or action name was set into IntentFilter for Zebra device |
| [resultListener](result-listener.md) | [JVM]<br>abstract var [~~resultListener~~](result-listener.md): (barcode: String?) -&gt; Unit?<br>Listener to handle the scan result for special cases. E,g, the physical button clicked on special device for laser scanning |
| [scanResultListener](scan-result-listener.md) | [JVM]<br>abstract var [scanResultListener](scan-result-listener.md): [FioriBarcodeScanResultListener](../-fiori-barcode-scan-result-listener/index.md)?<br>Listener to handle the scan result for special cases. E,g, the physical button clicked on special device for laser scanning or the bluetooth scan result |
