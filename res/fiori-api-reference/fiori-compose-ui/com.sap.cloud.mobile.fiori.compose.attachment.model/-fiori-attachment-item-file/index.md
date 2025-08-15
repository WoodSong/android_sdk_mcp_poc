//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentItemFile](index.md)

# FioriAttachmentItemFile

interface [FioriAttachmentItemFile](index.md)

The Parcelable concrete model class of [FioriAttachmentItemFile](index.md) should provide the information for a file resources. E,g, the name, size, date for a file

#### Inheritors

| |
|---|
| [DefaultFioriAttachmentItemFile](../-default-fiori-attachment-item-file/index.md) |

## Functions

| Name | Summary |
|---|---|
| [displayName](display-name.md) | [JVM]<br>abstract fun [displayName](display-name.md)(): String<br>file name for the file resource |
| [extension](extension.md) | [JVM]<br>abstract fun [extension](extension.md)(): String<br>file extension |
| [fileAuthority](file-authority.md) | [JVM]<br>abstract fun [fileAuthority](file-authority.md)(): String<br>The authority of a FileProvider defined in a <provider> element in the app's manifest. It was used to get the Uri for a file with FileProvider.getUriForFile |
| [fileDate](file-date.md) | [JVM]<br>abstract fun [fileDate](file-date.md)(): Long<br>file date |
| [fileSize](file-size.md) | [JVM]<br>abstract fun [fileSize](file-size.md)(): Double<br>file size |
| [formattedFileDate](formatted-file-date.md) | [JVM]<br>abstract fun [formattedFileDate](formatted-file-date.md)(): String<br>formatted string file date |
| [formattedFileSize](formatted-file-size.md) | [JVM]<br>abstract fun [formattedFileSize](formatted-file-size.md)(): String<br>formatted string file size |
| [mimeType](mime-type.md) | [JVM]<br>abstract fun [mimeType](mime-type.md)(): String<br>mimeType of the file |
| [uri](uri.md) | [JVM]<br>abstract fun [uri](uri.md)(): Uri<br>Uri for the file resource |
