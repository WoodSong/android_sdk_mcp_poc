//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentItemThumbnailHandler](index.md)

# FioriAttachmentItemThumbnailHandler

interface [FioriAttachmentItemThumbnailHandler](index.md)

The Parcelable concrete class of [FioriAttachmentItemThumbnailHandler](index.md) provide the ability to handle the thumbnail image related information.

#### Inheritors

| |
|---|
| [DefaultFioriAttachmentItemThumbnailHandler](../-default-fiori-attachment-item-thumbnail-handler/index.md) |

## Functions

| Name | Summary |
|---|---|
| [getThumbnail](get-thumbnail.md) | [JVM]<br>@Composable<br>abstract fun [getThumbnail](get-thumbnail.md)(itemFile: [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md), viewModeType: [FioriAttachmentViewModeType](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-view-mode-type/index.md), colors: [FioriAttachmentColors](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-colors/index.md)): [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md)<br>Provide the thumbnail for the attachment item. |
| [getThumbnailContentDescription](get-thumbnail-content-description.md) | [JVM]<br>@Composable<br>abstract fun [getThumbnailContentDescription](get-thumbnail-content-description.md)(itemFile: [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md)): String<br>Provide the content description for attachment item's thumbnail |
| [isScaledThumbnail](is-scaled-thumbnail.md) | [JVM]<br>@Composable<br>abstract fun [isScaledThumbnail](is-scaled-thumbnail.md)(itemFile: [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md)): Boolean<br>Whether scale the thumbnail image size. By default, all image will use 40x40 dp size for the file which mime-type was NOT 'image' and 'video' in grid mode and 24x24 dp size in list mode. See FioriAttachmentDefaults.styles(listItemThumbnailImageSize, gridItemThumbnailImageSize) |
