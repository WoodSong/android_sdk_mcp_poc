//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.labels.model](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriLabelIconType](-fiori-label-icon-type/index.md) | [JVM]<br>enum [FioriLabelIconType](-fiori-label-icon-type/index.md) : Enum&lt;[FioriLabelIconType](-fiori-label-icon-type/index.md)&gt; |
| [FioriLabelItemData](-fiori-label-item-data/index.md) | [JVM]<br>data class [FioriLabelItemData](-fiori-label-item-data/index.md)(val label: String? = null, val iconType: [FioriLabelIconType](-fiori-label-icon-type/index.md) = FioriLabelIconType.ICON, val icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val thumbnail: [FioriImageThumbnail](../com.sap.cloud.mobile.fiori.compose.common/-fiori-image-thumbnail/index.md)? = null, val avatar: [FioriAvatarData](../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md)? = null, val color: [FioriSemanticColors](../com.sap.cloud.mobile.fiori.compose.common/-fiori-semantic-colors/index.md)? = null, val isIconAtStart: Boolean = true)<br>Data class for displaying a single label inside FioriStatusInfoLabel component |
| [FioriStatusInfoLabelData](-fiori-status-info-label-data/index.md) | [JVM]<br>data class [FioriStatusInfoLabelData](-fiori-status-info-label-data/index.md)(val orientation: [FioriLayoutOrientation](../com.sap.cloud.mobile.fiori.compose.common/-fiori-layout-orientation/index.md) = FioriLayoutOrientation.Horizontal, val items: List&lt;[FioriLabelItemData](-fiori-label-item-data/index.md)&gt;, val hasSeparator: Boolean = false, val separator: String? = null, val horizontalAlignment: Alignment.Horizontal? = null)<br>Data class for FioriStatusInfoLabel component |
