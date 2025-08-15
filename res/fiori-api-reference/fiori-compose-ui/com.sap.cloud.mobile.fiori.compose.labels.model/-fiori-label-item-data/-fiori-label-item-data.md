//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.labels.model](../index.md)/[FioriLabelItemData](index.md)/[FioriLabelItemData](-fiori-label-item-data.md)

# FioriLabelItemData

[JVM]\
constructor(label: String? = null, iconType: [FioriLabelIconType](../-fiori-label-icon-type/index.md) = FioriLabelIconType.ICON, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, thumbnail: [FioriImageThumbnail](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-thumbnail/index.md)? = null, avatar: [FioriAvatarData](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md)? = null, color: [FioriSemanticColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null, isIconAtStart: Boolean = true)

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
