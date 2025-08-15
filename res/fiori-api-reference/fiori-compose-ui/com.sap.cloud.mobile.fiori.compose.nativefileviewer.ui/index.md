//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.nativefileviewer.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FileHandler](-file-handler/index.md) | [JVM]<br>interface [FileHandler](-file-handler/index.md) |
| [FileViewerError](-file-viewer-error/index.md) | [JVM]<br>sealed class [FileViewerError](-file-viewer-error/index.md) |
| [FioriCustomForwardPlayer](-fiori-custom-forward-player/index.md) | [JVM]<br>class [FioriCustomForwardPlayer](-fiori-custom-forward-player/index.md)(player: Player, customSeekForwardIncrement: Long, customSeekBackIncrement: Long) : ForwardingPlayer |
| [Recycler](-recycler/index.md) | [JVM]<br>class [Recycler](-recycler/index.md) |
| [SeekIncrement](-seek-increment/index.md) | [JVM]<br>data class [SeekIncrement](-seek-increment/index.md)(val seekForwardIncrement: Long = 10000, val seekBackIncrement: Long = 10000)<br>customized seek-back increment and seek-forward increment of Audio/Video. |
| [ZipNavigator](-zip-navigator/index.md) | [JVM]<br>class [ZipNavigator](-zip-navigator/index.md) |

## Functions

| Name | Summary |
|---|---|
| [bitmapRotate](bitmap-rotate.md) | [JVM]<br>fun [bitmapRotate](bitmap-rotate.md)(bitmap: Bitmap, degree: Int, maxDimension: Int = 0): Bitmap |
| [FioriMediaPlayer](-fiori-media-player.md) | [JVM]<br>@Composable<br>fun [FioriMediaPlayer](-fiori-media-player.md)(modifier: Modifier, uri: Uri)<br>The player that can play Audio/Video stream. As the backbone of the player is ExoPlayer, look up [Supported format](https://exoplayer.dev/supported-formats.html) to make sure the stream is supported |
| [FioriNativeFileViewer](-fiori-native-file-viewer.md) | [JVM]<br>@Composable<br>fun [FioriNativeFileViewer](-fiori-native-file-viewer.md)(modifier: Modifier = Modifier, file: File, state: [FioriNativeFileViewerState](../com.sap.cloud.mobile.fiori.compose.nativefileviewer.model/-fiori-native-file-viewer-state/index.md) = rememberNativeFileViewerState(null))<br>@Composable<br>fun [FioriNativeFileViewer](-fiori-native-file-viewer.md)(file: File, modifier: Modifier = Modifier.fillMaxSize(), mimeType: String? = null, state: [FioriNativeFileViewerState](../com.sap.cloud.mobile.fiori.compose.nativefileviewer.model/-fiori-native-file-viewer-state/index.md) = rememberNativeFileViewerState(), dismissCallback: () -&gt; Unit = {}, errorCallback: ([FileViewerError](-file-viewer-error/index.md)) -&gt; Unit = {})<br>Viewer that can handle files of several types, including Text, Audio/Video, Image, PDF, Zip. |

## Properties

| Name | Summary |
|---|---|
| [LocalFileHandler](-local-file-handler.md) | [JVM]<br>val [LocalFileHandler](-local-file-handler.md): ProvidableCompositionLocal&lt;[FileHandler](-file-handler/index.md)&gt; |
| [LocalPlayerSeekIncrement](-local-player-seek-increment.md) | [JVM]<br>val [LocalPlayerSeekIncrement](-local-player-seek-increment.md): ProvidableCompositionLocal&lt;[SeekIncrement](-seek-increment/index.md)&gt; |
| [LocalZipDestFolder](-local-zip-dest-folder.md) | [JVM]<br>val [LocalZipDestFolder](-local-zip-dest-folder.md): ProvidableCompositionLocal&lt;String&gt; |
| [LocalZipRecycler](-local-zip-recycler.md) | [JVM]<br>val [LocalZipRecycler](-local-zip-recycler.md): ProvidableCompositionLocal&lt;[Recycler](-recycler/index.md)&gt; |
| [LocalZipViewNavigator](-local-zip-view-navigator.md) | [JVM]<br>val [LocalZipViewNavigator](-local-zip-view-navigator.md): ProvidableCompositionLocal&lt;[ZipNavigator](-zip-navigator/index.md)&gt; |
| [MaxImageDimension](-max-image-dimension.md) | [JVM]<br>val [MaxImageDimension](-max-image-dimension.md): ProvidableCompositionLocal&lt;Int&gt; |
