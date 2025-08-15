//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.nativefileviewer.model](../index.md)/[FioriNativeFileViewerState](index.md)/[printFile](print-file.md)

# printFile

[JVM]\
fun [printFile](print-file.md)(context: Context): Boolean

Print the file, only [HandleType.Text](../-handle-type/-text/index.md), [HandleType.Image](../-handle-type/-image/index.md) and [HandleType.PDF](../-handle-type/-p-d-f/index.md) can be printed.

#### Return

Whether the jobs to be done is sent to PrintManager

#### Parameters

JVM

| | |
|---|---|
| context | This context has to be Activity context, or Exception will be thrown in PrintManager |
