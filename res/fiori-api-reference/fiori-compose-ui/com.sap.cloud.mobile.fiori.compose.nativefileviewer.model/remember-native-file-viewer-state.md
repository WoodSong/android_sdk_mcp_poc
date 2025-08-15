//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.nativefileviewer.model](index.md)/[rememberNativeFileViewerState](remember-native-file-viewer-state.md)

# rememberNativeFileViewerState

[JVM]\

@Composable

fun [rememberNativeFileViewerState](remember-native-file-viewer-state.md)(password: String? = null, decodedCallback: () -&gt; Unit = {}, invalidPasswordCallback: () -&gt; Unit = {}): [FioriNativeFileViewerState](-fiori-native-file-viewer-state/index.md)

Function to create the instance of [FioriNativeFileViewerState](-fiori-native-file-viewer-state/index.md)

#### Return

[FioriNativeFileViewerState](-fiori-native-file-viewer-state/index.md) instance that is created

#### Parameters

JVM

| | |
|---|---|
| password | If this is an encrypted PDF file, use [password](remember-native-file-viewer-state.md) to decrpyt this file. Setting it to null implies the PDF file is not encrypted. |
| decodedCallback | If the PDF file is successfully decrpyted with [password](remember-native-file-viewer-state.md), this callback will be triggered. |
| invalidPasswordCallback | If the PDF file cannot be decrypted with [password](remember-native-file-viewer-state.md) correctly, this callback will be triggered. |
