//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.nativefileviewer.ui](../index.md)/[FileHandler](index.md)/[handleFile](handle-file.md)

# handleFile

[JVM]\
open fun [handleFile](handle-file.md)(file: File, mimeType: String? = null): [HandleType](../../com.sap.cloud.mobile.fiori.compose.nativefileviewer.model/-handle-type/index.md)

Determine the file mime type using the file extension.

#### Return

[HandleType](../../com.sap.cloud.mobile.fiori.compose.nativefileviewer.model/-handle-type/index.md) that will be received by [FioriNativeFileViewer](../-fiori-native-file-viewer.md), if the file extension is not recognized,[HandleType.Other](../../com.sap.cloud.mobile.fiori.compose.nativefileviewer.model/-handle-type/-other/index.md) will be returned and this file will be handled by internal WebView. If [HandleType.Customized](../../com.sap.cloud.mobile.fiori.compose.nativefileviewer.model/-handle-type/-customized/index.md) is returned, [FioriNativeFileViewer](../-fiori-native-file-viewer.md) will be composed of nothing, developer can add the interception in this method implement.

#### Parameters

JVM

| | |
|---|---|
| file | File to be handled |
| mimeType | MimeType provided as fallback if [HandleType.Other](../../com.sap.cloud.mobile.fiori.compose.nativefileviewer.model/-handle-type/-other/index.md) is returned for the recognized MimeType of the file, to then try again with the param |
