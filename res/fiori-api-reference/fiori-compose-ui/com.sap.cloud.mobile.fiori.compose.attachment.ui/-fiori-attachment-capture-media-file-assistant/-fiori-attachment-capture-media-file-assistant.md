//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentCaptureMediaFileAssistant](index.md)/[FioriAttachmentCaptureMediaFileAssistant](-fiori-attachment-capture-media-file-assistant.md)

# FioriAttachmentCaptureMediaFileAssistant

[JVM]\
constructor(authority: String, isCaptureVideo: Boolean = false, pictureFolderName: String = Environment.DIRECTORY_PICTURES, videoFolderName: String = &quot;Videos&quot;)

#### Parameters

JVM

| | |
|---|---|
| authority | the file provider authority. SeeFileProvider.getUriForFile |
| isCaptureVideo | to capture video or image. True means to capture video. |
| pictureFolderName | the folder name to store the captured image. By default, it was Environment.DIRECTORY_PICTURES and it was under the folder get used by Context.getExternalFilesDir |
| videoFolderName | the folder name to store the captured video. By default, it was 'Videos' and it was under the folder get used by Context.getExternalFilesDir |
