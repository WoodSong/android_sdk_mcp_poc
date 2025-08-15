//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[DefaultFioriAttachmentItemThumbnailHandler](index.md)/[isScaledThumbnail](is-scaled-thumbnail.md)

# isScaledThumbnail

[JVM]\

@Composable

open override fun [isScaledThumbnail](is-scaled-thumbnail.md)(itemFile: [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md)): Boolean

Whether scale the thumbnail image size. By default, all image will use 40x40 dp size for the file which mime-type was NOT 'image' and 'video' in grid mode and 24x24 dp size in list mode. See FioriAttachmentDefaults.styles(listItemThumbnailImageSize, gridItemThumbnailImageSize)

#### Parameters

JVM

| | |
|---|---|
| itemFile | a instance of [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md) |
