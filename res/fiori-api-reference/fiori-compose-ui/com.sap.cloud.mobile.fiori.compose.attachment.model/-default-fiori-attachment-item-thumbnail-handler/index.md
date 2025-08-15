//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[DefaultFioriAttachmentItemThumbnailHandler](index.md)

# DefaultFioriAttachmentItemThumbnailHandler

[JVM]\
open class [DefaultFioriAttachmentItemThumbnailHandler](index.md) : [FioriAttachmentItemThumbnailHandler](../-fiori-attachment-item-thumbnail-handler/index.md), Parcelable

The default concrete class of [FioriAttachmentItemThumbnailHandler](../-fiori-attachment-item-thumbnail-handler/index.md) which provide the ability to handle the information related with the thumbnail for attachment item

## Constructors

| | |
|---|---|
| [DefaultFioriAttachmentItemThumbnailHandler](-default-fiori-attachment-item-thumbnail-handler.md) | [JVM]<br>constructor() |

## Types

| Name | Summary |
|---|---|
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [getThumbnail](get-thumbnail.md) | [JVM]<br>@Composable<br>open override fun [getThumbnail](get-thumbnail.md)(itemFile: [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md), viewModeType: [FioriAttachmentViewModeType](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-view-mode-type/index.md), colors: [FioriAttachmentColors](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-colors/index.md)): [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md)<br>Provide the thumbnail for the attachment item. |
| [getThumbnailContentDescription](get-thumbnail-content-description.md) | [JVM]<br>@Composable<br>open override fun [getThumbnailContentDescription](get-thumbnail-content-description.md)(itemFile: [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md)): String<br>Provide the content description for attachment item's thumbnail |
| [isScaledThumbnail](is-scaled-thumbnail.md) | [JVM]<br>@Composable<br>open override fun [isScaledThumbnail](is-scaled-thumbnail.md)(itemFile: [FioriAttachmentItemFile](../-fiori-attachment-item-file/index.md)): Boolean<br>Whether scale the thumbnail image size. By default, all image will use 40x40 dp size for the file which mime-type was NOT 'image' and 'video' in grid mode and 24x24 dp size in list mode. See FioriAttachmentDefaults.styles(listItemThumbnailImageSize, gridItemThumbnailImageSize) |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |
