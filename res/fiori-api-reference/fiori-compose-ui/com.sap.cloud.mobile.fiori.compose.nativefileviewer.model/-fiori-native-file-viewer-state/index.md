//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.nativefileviewer.model](../index.md)/[FioriNativeFileViewerState](index.md)

# FioriNativeFileViewerState

[JVM]\
class [FioriNativeFileViewerState](index.md)

Use [rememberNativeFileViewerState](../remember-native-file-viewer-state.md) to create the instance of this class

## Functions

| Name | Summary |
|---|---|
| [printFile](print-file.md) | [JVM]<br>fun [printFile](print-file.md)(context: Context): Boolean<br>Print the file, only [HandleType.Text](../-handle-type/-text/index.md), [HandleType.Image](../-handle-type/-image/index.md) and [HandleType.PDF](../-handle-type/-p-d-f/index.md) can be printed. |

## Properties

| Name | Summary |
|---|---|
| [printerAvailable](printer-available.md) | [JVM]<br>val [printerAvailable](printer-available.md): State&lt;Boolean&gt;<br>Indicates whether the printer is available. If not, [printFile](print-file.md) will do nothing. |
