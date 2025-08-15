//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.util](../index.md)/[FioriBluetoothBarcodeScanner](index.md)

# FioriBluetoothBarcodeScanner

[JVM]\
interface [FioriBluetoothBarcodeScanner](index.md)

Interface for bluetooth barcode scanner.

The Bluetooth Barcode Scanner supports two scan mode. See [FioriBluetoothScanMode.TIME_INTERVAL](../-fiori-bluetooth-scan-mode/-t-i-m-e_-i-n-t-e-r-v-a-l/index.md) and [FioriBluetoothScanMode.PREFIX_SUFFIX](../-fiori-bluetooth-scan-mode/-p-r-e-f-i-x_-s-u-f-f-i-x/index.md).

To start scan a focused compose function's Modifier.onPreviewKeyEvent method. E,g,

val fioriBarcodeScannerManager = LocalFioriBarcodeScannerManager.current fioriBarcodeScannerManager.scanResultListener = object: FioriBarcodeScanResultListener{     override fun onResult(barcode: String?, bluetoothScanInput: String?) {} } Column(     modifier = Modifier.focusRequester(focusRequester).focusable()       .onPreviewKeyEvent {            fioriBarcodeScannerManager.bluetoothScanner.requestScan(event)            false        } ){}

## Functions

| Name | Summary |
|---|---|
| [config](config.md) | [JVM]<br>abstract fun [config](config.md)(config: [FioriBluetoothScannerConfig](../-fiori-bluetooth-scanner-config/index.md))<br>Config the barcode scanner |
| [requestScan](request-scan.md) | [JVM]<br>abstract fun [requestScan](request-scan.md)(event: KeyEvent)<br>Requests to scan the barcode |
| [setResultListener](set-result-listener.md) | [JVM]<br>abstract fun [setResultListener](set-result-listener.md)(listener: [FioriBarcodeScanResultListener](../../com.sap.cloud.mobile.fiori.compose.text.ui/-fiori-barcode-scan-result-listener/index.md))<br>Sets the result listener to get the scan result |
