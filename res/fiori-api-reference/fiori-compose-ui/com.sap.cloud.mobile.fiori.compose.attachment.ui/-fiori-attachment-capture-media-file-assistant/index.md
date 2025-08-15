//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentCaptureMediaFileAssistant](index.md)

# FioriAttachmentCaptureMediaFileAssistant

open class [~~FioriAttachmentCaptureMediaFileAssistant~~](index.md)(val authority: String, val isCaptureVideo: Boolean = false, val pictureFolderName: String = Environment.DIRECTORY_PICTURES, val videoFolderName: String = &quot;Videos&quot;)---

### Deprecated

Use the composable lambda expression property 'uri' in FioriAttachmentCaptureVideoActionProcessor or FioriAttachmentCapturePictureActionProcessor

---

Assistant class for [FioriAttachmentCaptureMediaActionProcessor](../-fiori-attachment-capture-media-action-processor/index.md) and provide the temporary file to store the captured video or image by camera.

By default, the root folder to store was got by Context.getExternalFilesDir. It can be customized by override the method [getTempFile](get-temp-file.md). The declaring of 'androidx.core.content.FileProvider' in App's Manifest.xml was mandatory. The full path which was used to stored the captured video and image should match what declared in xml which was declared in 'android.support.FILE_PROVIDER_PATHS' for this FileProvider.

#### Parameters

JVM

| | |
|---|---|
| authority | the file provider authority. SeeFileProvider.getUriForFile |
| isCaptureVideo | to capture video or image. True means to capture video. |
| pictureFolderName | the folder name to store the captured image. By default, it was Environment.DIRECTORY_PICTURES and it was under the folder get used by Context.getExternalFilesDir |
| videoFolderName | the folder name to store the captured video. By default, it was 'Videos' and it was under the folder get used by Context.getExternalFilesDir |

## Constructors

| | |
|---|---|
| [FioriAttachmentCaptureMediaFileAssistant](-fiori-attachment-capture-media-file-assistant.md) | [JVM]<br>constructor(authority: String, isCaptureVideo: Boolean = false, pictureFolderName: String = Environment.DIRECTORY_PICTURES, videoFolderName: String = &quot;Videos&quot;) |

## Functions

| Name | Summary |
|---|---|
| [getTempFile](get-temp-file.md) | [JVM]<br>open fun [getTempFile](get-temp-file.md)(context: Context): File<br>Get the temporary file to store the captured image or video |
| [getUriForFile](get-uri-for-file.md) | [JVM]<br>open fun [getUriForFile](get-uri-for-file.md)(context: Context, file: File): Uri<br>Get the Uri form a file. |

## Properties

| Name | Summary |
|---|---|
| [authority](authority.md) | [JVM]<br>val [authority](authority.md): String |
| [isCaptureVideo](is-capture-video.md) | [JVM]<br>val [isCaptureVideo](is-capture-video.md): Boolean = false |
| [pictureFolderName](picture-folder-name.md) | [JVM]<br>val [pictureFolderName](picture-folder-name.md): String |
| [videoFolderName](video-folder-name.md) | [JVM]<br>val [videoFolderName](video-folder-name.md): String |
