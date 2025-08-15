//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.nativefileviewer.ui](../index.md)/[FioriCustomForwardPlayer](index.md)

# FioriCustomForwardPlayer

[JVM]\
class [FioriCustomForwardPlayer](index.md)(player: Player, customSeekForwardIncrement: Long, customSeekBackIncrement: Long) : ForwardingPlayer

## Constructors

| | |
|---|---|
| [FioriCustomForwardPlayer](-fiori-custom-forward-player.md) | [JVM]<br>constructor(player: Player, customSeekForwardIncrement: Long, customSeekBackIncrement: Long) |

## Functions

| Name | Summary |
|---|---|
| [addListener](index.md#333771447%2FFunctions%2F1885615859) | [JVM]<br>open override fun [addListener](index.md#333771447%2FFunctions%2F1885615859)(p0: Player.Listener) |
| [addMediaItem](index.md#-1539391470%2FFunctions%2F1885615859) | [JVM]<br>open override fun [addMediaItem](index.md#-1539391470%2FFunctions%2F1885615859)(p0: MediaItem)<br>open override fun [addMediaItem](index.md#659247923%2FFunctions%2F1885615859)(p0: Int, p1: MediaItem) |
| [addMediaItems](index.md#1084895509%2FFunctions%2F1885615859) | [JVM]<br>open override fun [addMediaItems](index.md#1084895509%2FFunctions%2F1885615859)(p0: MutableList&lt;MediaItem&gt;)<br>open override fun [addMediaItems](index.md#-84577464%2FFunctions%2F1885615859)(p0: Int, p1: MutableList&lt;MediaItem&gt;) |
| [canAdvertiseSession](index.md#-1610962843%2FFunctions%2F1885615859) | [JVM]<br>open override fun [canAdvertiseSession](index.md#-1610962843%2FFunctions%2F1885615859)(): Boolean |
| [clearMediaItems](index.md#-2059054309%2FFunctions%2F1885615859) | [JVM]<br>open override fun [clearMediaItems](index.md#-2059054309%2FFunctions%2F1885615859)() |
| [clearVideoSurface](index.md#344783845%2FFunctions%2F1885615859) | [JVM]<br>open override fun [clearVideoSurface](index.md#344783845%2FFunctions%2F1885615859)()<br>open override fun [clearVideoSurface](index.md#-562246655%2FFunctions%2F1885615859)(@Nullablep0: Surface?) |
| [clearVideoSurfaceHolder](index.md#-1975368615%2FFunctions%2F1885615859) | [JVM]<br>open override fun [clearVideoSurfaceHolder](index.md#-1975368615%2FFunctions%2F1885615859)(@Nullablep0: SurfaceHolder?) |
| [clearVideoSurfaceView](index.md#-1819442229%2FFunctions%2F1885615859) | [JVM]<br>open override fun [clearVideoSurfaceView](index.md#-1819442229%2FFunctions%2F1885615859)(@Nullablep0: SurfaceView?) |
| [clearVideoTextureView](index.md#-1348721369%2FFunctions%2F1885615859) | [JVM]<br>open override fun [clearVideoTextureView](index.md#-1348721369%2FFunctions%2F1885615859)(@Nullablep0: TextureView?) |
| [decreaseDeviceVolume](index.md#1514126184%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~decreaseDeviceVolume~~](index.md#1514126184%2FFunctions%2F1885615859)()<br>open override fun [decreaseDeviceVolume](index.md#572560134%2FFunctions%2F1885615859)(p0: Int) |
| [getApplicationLooper](index.md#-608662581%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getApplicationLooper](index.md#-608662581%2FFunctions%2F1885615859)(): Looper |
| [getAudioAttributes](index.md#372388607%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getAudioAttributes](index.md#372388607%2FFunctions%2F1885615859)(): AudioAttributes |
| [getAvailableCommands](index.md#866386203%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getAvailableCommands](index.md#866386203%2FFunctions%2F1885615859)(): Player.Commands |
| [getBufferedPercentage](index.md#1503546933%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getBufferedPercentage](index.md#1503546933%2FFunctions%2F1885615859)(): Int |
| [getBufferedPosition](index.md#1435411206%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getBufferedPosition](index.md#1435411206%2FFunctions%2F1885615859)(): Long |
| [getContentBufferedPosition](index.md#85694091%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getContentBufferedPosition](index.md#85694091%2FFunctions%2F1885615859)(): Long |
| [getContentDuration](index.md#-1430605921%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getContentDuration](index.md#-1430605921%2FFunctions%2F1885615859)(): Long |
| [getContentPosition](index.md#2047092138%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getContentPosition](index.md#2047092138%2FFunctions%2F1885615859)(): Long |
| [getCurrentAdGroupIndex](index.md#-1746236067%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getCurrentAdGroupIndex](index.md#-1746236067%2FFunctions%2F1885615859)(): Int |
| [getCurrentAdIndexInAdGroup](index.md#1060714283%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getCurrentAdIndexInAdGroup](index.md#1060714283%2FFunctions%2F1885615859)(): Int |
| [getCurrentCues](index.md#546308115%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getCurrentCues](index.md#546308115%2FFunctions%2F1885615859)(): CueGroup |
| [getCurrentLiveOffset](index.md#836190324%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getCurrentLiveOffset](index.md#836190324%2FFunctions%2F1885615859)(): Long |
| [getCurrentManifest](index.md#604486244%2FFunctions%2F1885615859) | [JVM]<br>@Nullable<br>open override fun [getCurrentManifest](index.md#604486244%2FFunctions%2F1885615859)(): Any? |
| [getCurrentMediaItem](index.md#1638132560%2FFunctions%2F1885615859) | [JVM]<br>@Nullable<br>open override fun [getCurrentMediaItem](index.md#1638132560%2FFunctions%2F1885615859)(): MediaItem? |
| [getCurrentMediaItemIndex](index.md#42644376%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getCurrentMediaItemIndex](index.md#42644376%2FFunctions%2F1885615859)(): Int |
| [getCurrentPeriodIndex](index.md#1437259670%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getCurrentPeriodIndex](index.md#1437259670%2FFunctions%2F1885615859)(): Int |
| [getCurrentPosition](index.md#-1912292182%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getCurrentPosition](index.md#-1912292182%2FFunctions%2F1885615859)(): Long |
| [getCurrentTimeline](index.md#1067887762%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getCurrentTimeline](index.md#1067887762%2FFunctions%2F1885615859)(): Timeline |
| [getCurrentTracks](index.md#-863249493%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getCurrentTracks](index.md#-863249493%2FFunctions%2F1885615859)(): Tracks |
| [getCurrentWindowIndex](index.md#1113162117%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~getCurrentWindowIndex~~](index.md#1113162117%2FFunctions%2F1885615859)(): Int |
| [getDeviceInfo](index.md#897090122%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getDeviceInfo](index.md#897090122%2FFunctions%2F1885615859)(): DeviceInfo |
| [getDeviceVolume](index.md#-1606328674%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getDeviceVolume](index.md#-1606328674%2FFunctions%2F1885615859)(): Int |
| [getDuration](index.md#-1963759846%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getDuration](index.md#-1963759846%2FFunctions%2F1885615859)(): Long |
| [getMaxSeekToPreviousPosition](index.md#-867734443%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getMaxSeekToPreviousPosition](index.md#-867734443%2FFunctions%2F1885615859)(): Long |
| [getMediaItemAt](index.md#1015699040%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getMediaItemAt](index.md#1015699040%2FFunctions%2F1885615859)(p0: Int): MediaItem |
| [getMediaItemCount](index.md#375583286%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getMediaItemCount](index.md#375583286%2FFunctions%2F1885615859)(): Int |
| [getMediaMetadata](index.md#1284760601%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getMediaMetadata](index.md#1284760601%2FFunctions%2F1885615859)(): MediaMetadata |
| [getNextMediaItemIndex](index.md#-68354848%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getNextMediaItemIndex](index.md#-68354848%2FFunctions%2F1885615859)(): Int |
| [getNextWindowIndex](index.md#-1688928963%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~getNextWindowIndex~~](index.md#-1688928963%2FFunctions%2F1885615859)(): Int |
| [getPlaybackParameters](index.md#2107517481%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getPlaybackParameters](index.md#2107517481%2FFunctions%2F1885615859)(): PlaybackParameters |
| [getPlaybackState](index.md#-481431178%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getPlaybackState](index.md#-481431178%2FFunctions%2F1885615859)(): Int |
| [getPlaybackSuppressionReason](index.md#1647152240%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getPlaybackSuppressionReason](index.md#1647152240%2FFunctions%2F1885615859)(): Int |
| [getPlayerError](index.md#-26604059%2FFunctions%2F1885615859) | [JVM]<br>@Nullable<br>open override fun [getPlayerError](index.md#-26604059%2FFunctions%2F1885615859)(): PlaybackException? |
| [getPlaylistMetadata](index.md#1454648621%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getPlaylistMetadata](index.md#1454648621%2FFunctions%2F1885615859)(): MediaMetadata |
| [getPlayWhenReady](index.md#645915607%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getPlayWhenReady](index.md#645915607%2FFunctions%2F1885615859)(): Boolean |
| [getPreviousMediaItemIndex](index.md#1398050780%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getPreviousMediaItemIndex](index.md#1398050780%2FFunctions%2F1885615859)(): Int |
| [getPreviousWindowIndex](index.md#-1004360767%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~getPreviousWindowIndex~~](index.md#-1004360767%2FFunctions%2F1885615859)(): Int |
| [getRepeatMode](index.md#-1295954480%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getRepeatMode](index.md#-1295954480%2FFunctions%2F1885615859)(): Int |
| [getSeekBackIncrement](get-seek-back-increment.md) | [JVM]<br>open override fun [getSeekBackIncrement](get-seek-back-increment.md)(): Long |
| [getSeekForwardIncrement](get-seek-forward-increment.md) | [JVM]<br>open override fun [getSeekForwardIncrement](get-seek-forward-increment.md)(): Long |
| [getShuffleModeEnabled](index.md#224936233%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getShuffleModeEnabled](index.md#224936233%2FFunctions%2F1885615859)(): Boolean |
| [getSurfaceSize](index.md#1383911710%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getSurfaceSize](index.md#1383911710%2FFunctions%2F1885615859)(): Size |
| [getTotalBufferedDuration](index.md#-746001963%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getTotalBufferedDuration](index.md#-746001963%2FFunctions%2F1885615859)(): Long |
| [getTrackSelectionParameters](index.md#977692995%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getTrackSelectionParameters](index.md#977692995%2FFunctions%2F1885615859)(): TrackSelectionParameters |
| [getVideoSize](index.md#-658877488%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getVideoSize](index.md#-658877488%2FFunctions%2F1885615859)(): VideoSize |
| [getVolume](index.md#-379299692%2FFunctions%2F1885615859) | [JVM]<br>open override fun [getVolume](index.md#-379299692%2FFunctions%2F1885615859)(): Float |
| [getWrappedPlayer](index.md#1466955494%2FFunctions%2F1885615859) | [JVM]<br>open fun [getWrappedPlayer](index.md#1466955494%2FFunctions%2F1885615859)(): Player |
| [hasNext](index.md#535164503%2FFunctions%2F1885615859) | [JVM]<br>open operator override fun [~~hasNext~~](index.md#535164503%2FFunctions%2F1885615859)(): Boolean |
| [hasNextMediaItem](index.md#1801610572%2FFunctions%2F1885615859) | [JVM]<br>open override fun [hasNextMediaItem](index.md#1801610572%2FFunctions%2F1885615859)(): Boolean |
| [hasNextWindow](index.md#1492485319%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~hasNextWindow~~](index.md#1492485319%2FFunctions%2F1885615859)(): Boolean |
| [hasPrevious](index.md#-1305463725%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~hasPrevious~~](index.md#-1305463725%2FFunctions%2F1885615859)(): Boolean |
| [hasPreviousMediaItem](index.md#-996662576%2FFunctions%2F1885615859) | [JVM]<br>open override fun [hasPreviousMediaItem](index.md#-996662576%2FFunctions%2F1885615859)(): Boolean |
| [hasPreviousWindow](index.md#2055230915%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~hasPreviousWindow~~](index.md#2055230915%2FFunctions%2F1885615859)(): Boolean |
| [increaseDeviceVolume](index.md#968047684%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~increaseDeviceVolume~~](index.md#968047684%2FFunctions%2F1885615859)()<br>open override fun [increaseDeviceVolume](index.md#-608325406%2FFunctions%2F1885615859)(p0: Int) |
| [isCommandAvailable](index.md#-1604743476%2FFunctions%2F1885615859) | [JVM]<br>open override fun [isCommandAvailable](index.md#-1604743476%2FFunctions%2F1885615859)(p0: Int): Boolean |
| [isCurrentMediaItemDynamic](index.md#984072269%2FFunctions%2F1885615859) | [JVM]<br>open override fun [isCurrentMediaItemDynamic](index.md#984072269%2FFunctions%2F1885615859)(): Boolean |
| [isCurrentMediaItemLive](index.md#2071538370%2FFunctions%2F1885615859) | [JVM]<br>open override fun [isCurrentMediaItemLive](index.md#2071538370%2FFunctions%2F1885615859)(): Boolean |
| [isCurrentMediaItemSeekable](index.md#-493141476%2FFunctions%2F1885615859) | [JVM]<br>open override fun [isCurrentMediaItemSeekable](index.md#-493141476%2FFunctions%2F1885615859)(): Boolean |
| [isCurrentWindowDynamic](index.md#1742815414%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~isCurrentWindowDynamic~~](index.md#1742815414%2FFunctions%2F1885615859)(): Boolean |
| [isCurrentWindowLive](index.md#-701977863%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~isCurrentWindowLive~~](index.md#-701977863%2FFunctions%2F1885615859)(): Boolean |
| [isCurrentWindowSeekable](index.md#1553059539%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~isCurrentWindowSeekable~~](index.md#1553059539%2FFunctions%2F1885615859)(): Boolean |
| [isDeviceMuted](index.md#-2046642599%2FFunctions%2F1885615859) | [JVM]<br>open override fun [isDeviceMuted](index.md#-2046642599%2FFunctions%2F1885615859)(): Boolean |
| [isLoading](index.md#-1477929934%2FFunctions%2F1885615859) | [JVM]<br>open override fun [isLoading](index.md#-1477929934%2FFunctions%2F1885615859)(): Boolean |
| [isPlaying](index.md#-310576768%2FFunctions%2F1885615859) | [JVM]<br>open override fun [isPlaying](index.md#-310576768%2FFunctions%2F1885615859)(): Boolean |
| [isPlayingAd](index.md#-537375267%2FFunctions%2F1885615859) | [JVM]<br>open override fun [isPlayingAd](index.md#-537375267%2FFunctions%2F1885615859)(): Boolean |
| [moveMediaItem](index.md#-1099354079%2FFunctions%2F1885615859) | [JVM]<br>open override fun [moveMediaItem](index.md#-1099354079%2FFunctions%2F1885615859)(p0: Int, p1: Int) |
| [moveMediaItems](index.md#-21527065%2FFunctions%2F1885615859) | [JVM]<br>open override fun [moveMediaItems](index.md#-21527065%2FFunctions%2F1885615859)(p0: Int, p1: Int, p2: Int) |
| [next](index.md#-285065501%2FFunctions%2F1885615859) | [JVM]<br>open operator override fun [~~next~~](index.md#-285065501%2FFunctions%2F1885615859)() |
| [pause](index.md#-2062297362%2FFunctions%2F1885615859) | [JVM]<br>open override fun [pause](index.md#-2062297362%2FFunctions%2F1885615859)() |
| [play](index.md#-1169204798%2FFunctions%2F1885615859) | [JVM]<br>open override fun [play](index.md#-1169204798%2FFunctions%2F1885615859)() |
| [prepare](index.md#18995005%2FFunctions%2F1885615859) | [JVM]<br>open override fun [prepare](index.md#18995005%2FFunctions%2F1885615859)() |
| [previous](index.md#-1851959585%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~previous~~](index.md#-1851959585%2FFunctions%2F1885615859)() |
| [release](index.md#2034965565%2FFunctions%2F1885615859) | [JVM]<br>open override fun [release](index.md#2034965565%2FFunctions%2F1885615859)() |
| [removeListener](index.md#336667718%2FFunctions%2F1885615859) | [JVM]<br>open override fun [removeListener](index.md#336667718%2FFunctions%2F1885615859)(p0: Player.Listener) |
| [removeMediaItem](index.md#2084613679%2FFunctions%2F1885615859) | [JVM]<br>open override fun [removeMediaItem](index.md#2084613679%2FFunctions%2F1885615859)(p0: Int) |
| [removeMediaItems](index.md#1499800489%2FFunctions%2F1885615859) | [JVM]<br>open override fun [removeMediaItems](index.md#1499800489%2FFunctions%2F1885615859)(p0: Int, p1: Int) |
| [replaceMediaItem](index.md#189840512%2FFunctions%2F1885615859) | [JVM]<br>open override fun [replaceMediaItem](index.md#189840512%2FFunctions%2F1885615859)(p0: Int, p1: MediaItem) |
| [replaceMediaItems](index.md#-344503038%2FFunctions%2F1885615859) | [JVM]<br>open override fun [replaceMediaItems](index.md#-344503038%2FFunctions%2F1885615859)(p0: Int, p1: Int, p2: MutableList&lt;MediaItem&gt;) |
| [seekBack](seek-back.md) | [JVM]<br>open override fun [seekBack](seek-back.md)() |
| [seekForward](seek-forward.md) | [JVM]<br>open override fun [seekForward](seek-forward.md)() |
| [seekTo](index.md#-1930120490%2FFunctions%2F1885615859) | [JVM]<br>open override fun [seekTo](index.md#-1930120490%2FFunctions%2F1885615859)(p0: Long)<br>open override fun [seekTo](index.md#240934971%2FFunctions%2F1885615859)(p0: Int, p1: Long) |
| [seekToDefaultPosition](index.md#-1620636915%2FFunctions%2F1885615859) | [JVM]<br>open override fun [seekToDefaultPosition](index.md#-1620636915%2FFunctions%2F1885615859)()<br>open override fun [seekToDefaultPosition](index.md#-317171605%2FFunctions%2F1885615859)(p0: Int) |
| [seekToNext](index.md#2107539920%2FFunctions%2F1885615859) | [JVM]<br>open override fun [seekToNext](index.md#2107539920%2FFunctions%2F1885615859)() |
| [seekToNextMediaItem](index.md#1405923827%2FFunctions%2F1885615859) | [JVM]<br>open override fun [seekToNextMediaItem](index.md#1405923827%2FFunctions%2F1885615859)() |
| [seekToNextWindow](index.md#-1884565120%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~seekToNextWindow~~](index.md#-1884565120%2FFunctions%2F1885615859)() |
| [seekToPrevious](index.md#559176524%2FFunctions%2F1885615859) | [JVM]<br>open override fun [seekToPrevious](index.md#559176524%2FFunctions%2F1885615859)() |
| [seekToPreviousMediaItem](index.md#-1607613449%2FFunctions%2F1885615859) | [JVM]<br>open override fun [seekToPreviousMediaItem](index.md#-1607613449%2FFunctions%2F1885615859)() |
| [seekToPreviousWindow](index.md#-1621123588%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~seekToPreviousWindow~~](index.md#-1621123588%2FFunctions%2F1885615859)() |
| [setAudioAttributes](index.md#-1978477315%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setAudioAttributes](index.md#-1978477315%2FFunctions%2F1885615859)(p0: AudioAttributes, p1: Boolean) |
| [setDeviceMuted](index.md#-1585733208%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~setDeviceMuted~~](index.md#-1585733208%2FFunctions%2F1885615859)(p0: Boolean)<br>open override fun [setDeviceMuted](index.md#1565975221%2FFunctions%2F1885615859)(p0: Boolean, p1: Int) |
| [setDeviceVolume](index.md#-186387408%2FFunctions%2F1885615859) | [JVM]<br>open override fun [~~setDeviceVolume~~](index.md#-186387408%2FFunctions%2F1885615859)(p0: Int)<br>open override fun [setDeviceVolume](index.md#1447504685%2FFunctions%2F1885615859)(p0: Int, p1: Int) |
| [setMediaItem](index.md#-192901229%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setMediaItem](index.md#-192901229%2FFunctions%2F1885615859)(p0: MediaItem)<br>open override fun [setMediaItem](index.md#1586400145%2FFunctions%2F1885615859)(p0: MediaItem, p1: Boolean)<br>open override fun [setMediaItem](index.md#-1404568979%2FFunctions%2F1885615859)(p0: MediaItem, p1: Long) |
| [setMediaItems](index.md#958404020%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setMediaItems](index.md#958404020%2FFunctions%2F1885615859)(p0: MutableList&lt;MediaItem&gt;)<br>open override fun [setMediaItems](index.md#-704651440%2FFunctions%2F1885615859)(p0: MutableList&lt;MediaItem&gt;, p1: Boolean)<br>open override fun [setMediaItems](index.md#1095526659%2FFunctions%2F1885615859)(p0: MutableList&lt;MediaItem&gt;, p1: Int, p2: Long) |
| [setPlaybackParameters](index.md#-734134313%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setPlaybackParameters](index.md#-734134313%2FFunctions%2F1885615859)(p0: PlaybackParameters) |
| [setPlaybackSpeed](index.md#-322855395%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setPlaybackSpeed](index.md#-322855395%2FFunctions%2F1885615859)(p0: Float) |
| [setPlaylistMetadata](index.md#1364940503%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setPlaylistMetadata](index.md#1364940503%2FFunctions%2F1885615859)(p0: MediaMetadata) |
| [setPlayWhenReady](index.md#-157497880%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setPlayWhenReady](index.md#-157497880%2FFunctions%2F1885615859)(p0: Boolean) |
| [setRepeatMode](index.md#767285730%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setRepeatMode](index.md#767285730%2FFunctions%2F1885615859)(p0: Int) |
| [setShuffleModeEnabled](index.md#2107634978%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setShuffleModeEnabled](index.md#2107634978%2FFunctions%2F1885615859)(p0: Boolean) |
| [setTrackSelectionParameters](index.md#-1402197353%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setTrackSelectionParameters](index.md#-1402197353%2FFunctions%2F1885615859)(p0: TrackSelectionParameters) |
| [setVideoSurface](index.md#354084886%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setVideoSurface](index.md#354084886%2FFunctions%2F1885615859)(@Nullablep0: Surface?) |
| [setVideoSurfaceHolder](index.md#-1453987602%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setVideoSurfaceHolder](index.md#-1453987602%2FFunctions%2F1885615859)(@Nullablep0: SurfaceHolder?) |
| [setVideoSurfaceView](index.md#-236143904%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setVideoSurfaceView](index.md#-236143904%2FFunctions%2F1885615859)(@Nullablep0: SurfaceView?) |
| [setVideoTextureView](index.md#234576956%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setVideoTextureView](index.md#234576956%2FFunctions%2F1885615859)(@Nullablep0: TextureView?) |
| [setVolume](index.md#1041537945%2FFunctions%2F1885615859) | [JVM]<br>open override fun [setVolume](index.md#1041537945%2FFunctions%2F1885615859)(p0: Float) |
| [stop](index.md#-829275980%2FFunctions%2F1885615859) | [JVM]<br>open override fun [stop](index.md#-829275980%2FFunctions%2F1885615859)() |
