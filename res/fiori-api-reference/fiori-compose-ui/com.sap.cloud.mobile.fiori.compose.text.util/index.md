//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.util](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriBluetoothBarcodeScanner](-fiori-bluetooth-barcode-scanner/index.md) | [JVM]<br>interface [FioriBluetoothBarcodeScanner](-fiori-bluetooth-barcode-scanner/index.md)<br>Interface for bluetooth barcode scanner. |
| [FioriBluetoothScanMode](-fiori-bluetooth-scan-mode/index.md) | [JVM]<br>enum [FioriBluetoothScanMode](-fiori-bluetooth-scan-mode/index.md) : Enum&lt;[FioriBluetoothScanMode](-fiori-bluetooth-scan-mode/index.md)&gt; <br>Specify the scan mode for [FioriBluetoothScannerConfig](-fiori-bluetooth-scanner-config/index.md) TIME_INTERVAL - only the detectionInterval property takes effect |
| [FioriBluetoothScannerConfig](-fiori-bluetooth-scanner-config/index.md) | [JVM]<br>class [FioriBluetoothScannerConfig](-fiori-bluetooth-scanner-config/index.md) : Parcelable<br>Configuration for bluetooth scan. Now we support two scan modes, TIME_INTERVAL and PREFIX_SUFFIX. For TIME_INTERVAL mode, only the detectionInterval property takes effect. See [FioriBluetoothScanMode.TIME_INTERVAL](-fiori-bluetooth-scan-mode/-t-i-m-e_-i-n-t-e-r-v-a-l/index.md) For PREFIX_SUFFIX mode, the prefix, suffix and maxPrefixSuffixScanningInterval take effect together. See [FioriBluetoothScanMode.PREFIX_SUFFIX](-fiori-bluetooth-scan-mode/-p-r-e-f-i-x_-s-u-f-f-i-x/index.md) |
