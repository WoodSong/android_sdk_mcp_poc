//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[DefaultFioriAttachmentItemFile](index.md)

# DefaultFioriAttachmentItemFile

open class [DefaultFioriAttachmentItemFile](index.md) : [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md), Parcelable

the Default concrete class of [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md) which provide the name, size, date, mimeType, extension for a file with given Uri which was File or Content schema.

The parse(context: Context) method was mandatory to call after the instance of [DefaultFioriAttachmentItemFile](index.md) was initialized to parse the Uri to get the information like name, size, mimeType etc,.

If the Uri was File schema, the 'fileAuthority' property was mandatory to be assigned with a correct value. The authority of a FileProvider defined in a <provider> element in the app's manifest. It was used to get the Uri for a file with FileProvider.getUriForFile

#### Parameters

JVM

| | |
|---|---|
| uri | uri of the attachment resource file |

## Constructors

| | |
|---|---|
| [DefaultFioriAttachmentItemFile](-default-fiori-attachment-item-file.md) | [JVM]<br>constructor(uri: Uri) |

## Types

| Name | Summary |
|---|---|
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [displayName](display-name.md) | [JVM]<br>open override fun [displayName](display-name.md)(): String<br>Returns name for the file |
| [extension](extension.md) | [JVM]<br>open override fun [extension](extension.md)(): String<br>Returns file extension for the file |
| [fileAuthority](file-authority.md) | [JVM]<br>open override fun [fileAuthority](file-authority.md)(): String<br>Returns the authority of a FileProvider defined in a <provider> element in the app's manifest |
| [fileDate](file-date.md) | [JVM]<br>open override fun [fileDate](file-date.md)(): Long<br>Returns Date for the file |
| [fileSize](file-size.md) | [JVM]<br>open override fun [fileSize](file-size.md)(): Double<br>Returns size for the file |
| [formattedFileDate](formatted-file-date.md) | [JVM]<br>open override fun [formattedFileDate](formatted-file-date.md)(): String<br>Returns date by [DefaultFioriAttachmentItemFile.formatDate](-companion/format-date.md) for the file By default, the date format was 'dd/MM/yyyy' |
| [formattedFileSize](formatted-file-size.md) | [JVM]<br>open override fun [formattedFileSize](formatted-file-size.md)(): String<br>Returns formatted size by [DefaultFioriAttachmentItemFile.formatFileSize](-companion/format-file-size.md) for the file. By default, the size format was '#.B|kB|MB|GB|' |
| [mimeType](mime-type.md) | [JVM]<br>open override fun [mimeType](mime-type.md)(): String<br>Returns mimeType for the file |
| [parse](parse.md) | [JVM]<br>fun [parse](parse.md)(context: Context)<br>Parse the Uri to get the information for file like name, mimeType, size, date etc,. |
| [uri](uri.md) | [JVM]<br>open override fun [uri](uri.md)(): Uri<br>Returns Uri for the file |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [fileAuthority](file-authority.md) | [JVM]<br>var [fileAuthority](file-authority.md): String |
