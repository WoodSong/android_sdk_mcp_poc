//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.util](../index.md)/[FioriBluetoothScannerConfig](index.md)

# FioriBluetoothScannerConfig

[JVM]\
class [FioriBluetoothScannerConfig](index.md) : Parcelable

Configuration for bluetooth scan. Now we support two scan modes, TIME_INTERVAL and PREFIX_SUFFIX. For TIME_INTERVAL mode, only the detectionInterval property takes effect. See [FioriBluetoothScanMode.TIME_INTERVAL](../-fiori-bluetooth-scan-mode/-t-i-m-e_-i-n-t-e-r-v-a-l/index.md) For PREFIX_SUFFIX mode, the prefix, suffix and maxPrefixSuffixScanningInterval take effect together. See [FioriBluetoothScanMode.PREFIX_SUFFIX](../-fiori-bluetooth-scan-mode/-p-r-e-f-i-x_-s-u-f-f-i-x/index.md)

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [detectionInterval](detection-interval.md) | [JVM]<br>var [detectionInterval](detection-interval.md): Long |
| [maxPrefixSuffixScanningInterval](max-prefix-suffix-scanning-interval.md) | [JVM]<br>var [maxPrefixSuffixScanningInterval](max-prefix-suffix-scanning-interval.md): Long |
| [prefix](prefix.md) | [JVM]<br>var [prefix](prefix.md): String |
| [scanMode](scan-mode.md) | [JVM]<br>var [scanMode](scan-mode.md): [FioriBluetoothScanMode](../-fiori-bluetooth-scan-mode/index.md) |
| [suffix](suffix.md) | [JVM]<br>var [suffix](suffix.md): String |
