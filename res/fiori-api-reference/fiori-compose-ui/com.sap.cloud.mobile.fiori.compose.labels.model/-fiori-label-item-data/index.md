//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.labels.model](../index.md)/[FioriLabelItemData](index.md)

# FioriLabelItemData

data class [FioriLabelItemData](index.md)(val label: String? = null, val iconType: [FioriLabelIconType](../-fiori-label-icon-type/index.md) = FioriLabelIconType.ICON, val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val thumbnail: [FioriImageThumbnail](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-thumbnail/index.md)? = null, val avatar: [FioriAvatarData](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md)? = null, val color: [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null, val isIconAtStart: Boolean = true)

Data class for displaying a single label inside FioriStatusInfoLabel component

#### Parameters

JVM

| | |
|---|---|
| label | a String value that represents the text for the label. Can be null if the label is icon-only. |
| iconType | an enum determining the type of the icon in a label. Default is ICON. |
| icon | a [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) object defining the icon used in a label. |
| thumbnail | a [FioriImageThumbnail](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-thumbnail/index.md) object defining an image thumbnail when iconType is IMAGE. |
| avatar | a [FioriAvatarData](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md) object defining an avatar when iconType is AVATAR. |
| color | an optional [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md) enum defining the semantic color of the label. if it's null, the default label color is used. |
| isIconAtStart | a boolean value determining if the icon is in front of the text inside a label. Default is true. |

#### Throws

| | |
|---|---|
| IllegalArgumentException | when label and icon and thumbnail and avatar are all null at the same time. |

## Constructors

| | |
|---|---|
| [FioriLabelItemData](-fiori-label-item-data.md) | [JVM]<br>constructor(label: String? = null, iconType: [FioriLabelIconType](../-fiori-label-icon-type/index.md) = FioriLabelIconType.ICON, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, thumbnail: [FioriImageThumbnail](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-thumbnail/index.md)? = null, avatar: [FioriAvatarData](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md)? = null, color: [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null, isIconAtStart: Boolean = true) |

## Properties

| Name | Summary |
|---|---|
| [avatar](avatar.md) | [JVM]<br>val [avatar](avatar.md): [FioriAvatarData](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md)? = null |
| [color](color.md) | [JVM]<br>val [color](color.md): [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null |
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [iconType](icon-type.md) | [JVM]<br>val [iconType](icon-type.md): [FioriLabelIconType](../-fiori-label-icon-type/index.md) |
| [isIconAtStart](is-icon-at-start.md) | [JVM]<br>val [isIconAtStart](is-icon-at-start.md): Boolean = true |
| [label](label.md) | [JVM]<br>val [label](label.md): String? = null |
| [thumbnail](thumbnail.md) | [JVM]<br>val [thumbnail](thumbnail.md): [FioriImageThumbnail](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-thumbnail/index.md)? = null |
