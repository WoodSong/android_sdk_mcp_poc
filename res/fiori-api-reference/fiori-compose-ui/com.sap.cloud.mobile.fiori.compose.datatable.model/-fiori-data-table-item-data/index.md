//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.datatable.model](../index.md)/[FioriDataTableItemData](index.md)

# FioriDataTableItemData

data class [FioriDataTableItemData](index.md)(val label: String? = null, val iconType: [FioriDataTableIconType](../-fiori-data-table-icon-type/index.md) = FioriDataTableIconType.ICON, val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val thumbnail: [FioriImageThumbnail](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-thumbnail/index.md)? = null, val color: [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null, val isIconAtStart: Boolean = true)

Data class supplying data for a cell inside the FioriDataTable

#### Parameters

JVM

| | |
|---|---|
| label | : String, optional, the text for the cell content. |
| iconType | : enum [FioriDataTableIconType](../-fiori-data-table-icon-type/index.md), can be either Icon or Image, default is Icon. |
| icon | : FioriIcon, optional, the icon in the cell content, if iconType is Icon. |
| thumbnail | : FioriImageThumbnail, optional, the image thumbnail in the cell content, if iconType is Image. |
| color | : FioriSemanticColors, optional, one of the [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md) colors used for the cell. |
| isIconAtStart | : Boolean, whether the icon is in front of the label text or behind it. Default is true. |

## Constructors

| | |
|---|---|
| [FioriDataTableItemData](-fiori-data-table-item-data.md) | [JVM]<br>constructor(label: String? = null, iconType: [FioriDataTableIconType](../-fiori-data-table-icon-type/index.md) = FioriDataTableIconType.ICON, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, thumbnail: [FioriImageThumbnail](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-thumbnail/index.md)? = null, color: [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null, isIconAtStart: Boolean = true) |

## Properties

| Name | Summary |
|---|---|
| [color](color.md) | [JVM]<br>val [color](color.md): [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null |
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [iconType](icon-type.md) | [JVM]<br>val [iconType](icon-type.md): [FioriDataTableIconType](../-fiori-data-table-icon-type/index.md) |
| [isIconAtStart](is-icon-at-start.md) | [JVM]<br>val [isIconAtStart](is-icon-at-start.md): Boolean = true |
| [label](label.md) | [JVM]<br>val [label](label.md): String? = null |
| [thumbnail](thumbnail.md) | [JVM]<br>val [thumbnail](thumbnail.md): [FioriImageThumbnail](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-thumbnail/index.md)? = null |
