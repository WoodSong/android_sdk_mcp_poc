//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.nativefileviewer.ui](index.md)/[FioriMediaPlayer](-fiori-media-player.md)

# FioriMediaPlayer

[JVM]\

@Composable

fun [FioriMediaPlayer](-fiori-media-player.md)(modifier: Modifier, uri: Uri)

The player that can play Audio/Video stream. As the backbone of the player is ExoPlayer, look up [Supported format](https://exoplayer.dev/supported-formats.html) to make sure the stream is supported

Not to leak the ExoPlayer internally, the player instance is created locally in composition and will be released on the composable function disposed. So the side effect will be that the player instance will be released on device orientation changed by default. Developer need to handle the orientation change in AndroidManifest to ask the Activity which holds [FioriMediaPlayer](-fiori-media-player.md) not to change configuration on orientation changed so that the player instance will be preserved meantime

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier |
| uri | Uri of the live / local stream, files can also be played using File.toUri |
