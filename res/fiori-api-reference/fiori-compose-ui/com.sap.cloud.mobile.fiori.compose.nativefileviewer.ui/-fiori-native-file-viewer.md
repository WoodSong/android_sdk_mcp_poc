//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.nativefileviewer.ui](index.md)/[FioriNativeFileViewer](-fiori-native-file-viewer.md)

# FioriNativeFileViewer

[JVM]\

@Composable

fun [FioriNativeFileViewer](-fiori-native-file-viewer.md)(file: File, modifier: Modifier = Modifier.fillMaxSize(), mimeType: String? = null, state: [FioriNativeFileViewerState](../com.sap.cloud.mobile.fiori.compose.nativefileviewer.model/-fiori-native-file-viewer-state/index.md) = rememberNativeFileViewerState(), dismissCallback: () -&gt; Unit = {}, errorCallback: ([FileViewerError](-file-viewer-error/index.md)) -&gt; Unit = {})

Viewer that can handle files of several types, including Text, Audio/Video, Image, PDF, Zip.

Developers can customize the handling by overriding the composition provided by [LocalFileHandler](-local-file-handler.md).

Check [FileHandler.handleFile](-file-handler/handle-file.md) for detailed information of customizing handling

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier |
| file | File which is valid file in scoped storage to be handled |
| mimeType | MimeType provided as fallback try again with the param if with the file the [HandleType.Other](../com.sap.cloud.mobile.fiori.compose.nativefileviewer.model/-handle-type/-other/index.md) is returned |
| state | [FioriNativeFileViewerState](../com.sap.cloud.mobile.fiori.compose.nativefileviewer.model/-fiori-native-file-viewer-state/index.md) that preserved the printer state. |
| dismissCallback | It can be triggered when the internal viewer asks to close the viewer. |
| pdfErrorCallback | The callback can be triggered on failed to parse the [file](-fiori-native-file-viewer.md) as PDF file. |

[JVM]\

@Composable

fun [FioriNativeFileViewer](-fiori-native-file-viewer.md)(modifier: Modifier = Modifier, file: File, state: [FioriNativeFileViewerState](../com.sap.cloud.mobile.fiori.compose.nativefileviewer.model/-fiori-native-file-viewer-state/index.md) = rememberNativeFileViewerState(null))

Viewer that can handle files of several types, including Text, Audio/Video, Image, PDF, Zip.

Developers can customize the handling by overriding the composition provided by [LocalFileHandler](-local-file-handler.md).

Check [FileHandler.handleFile](-file-handler/handle-file.md) for detailed information of customizing handling

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier |
| file | File which is valid file in scoped storage to be handled |
| state | [FioriNativeFileViewerState](../com.sap.cloud.mobile.fiori.compose.nativefileviewer.model/-fiori-native-file-viewer-state/index.md) that preserved the printer state. |
