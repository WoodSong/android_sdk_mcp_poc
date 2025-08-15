//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectheader.model](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriObjectHeaderData](-fiori-object-header-data/index.md) | [JVM]<br>data class [FioriObjectHeaderData](-fiori-object-header-data/index.md)(var title: String, var detailImage: [FioriAvatarData](../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md)? = null, var subtitle: String? = null, var tags: List&lt;[FioriTagData](../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;? = null, var accessoryKpi: String? = null, var accessoryKpiLabel: String? = null, var status: [FioriObjectHeaderStatusData](-fiori-object-header-status-data/index.md)? = null, var subStatus: [FioriObjectHeaderStatusData](-fiori-object-header-status-data/index.md)? = null, var labelItems: List&lt;[FioriObjectHeaderLabelItemData](-fiori-object-header-label-item-data/index.md)&gt;? = null, var description: String? = null, var avatar: [FioriAvatarConstruct](../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null)<br>Data content of the ObjectHeader page. |
| [FioriObjectHeaderLabelItemData](-fiori-object-header-label-item-data/index.md) | [JVM]<br>data class [FioriObjectHeaderLabelItemData](-fiori-object-header-label-item-data/index.md)(val label: String, val icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val isIconAtStart: Boolean = true, val labelColor: Color? = null)<br>Data content of a label item in [FioriObjectHeader](../com.sap.cloud.mobile.fiori.compose.objectheader.ui/-fiori-object-header.md). |
| [FioriObjectHeaderStatusData](-fiori-object-header-status-data/index.md) | [JVM]<br>data class [FioriObjectHeaderStatusData](-fiori-object-header-status-data/index.md)(val label: String? = null, val icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val type: [FioriObjectHeaderStatusType](-fiori-object-header-status-type/index.md) = FioriObjectHeaderStatusType.Neutral, val isIconAtStart: Boolean = true)<br>Data content of [FioriObjectHeader](../com.sap.cloud.mobile.fiori.compose.objectheader.ui/-fiori-object-header.md) status. |
| [FioriObjectHeaderStatusLayout](-fiori-object-header-status-layout/index.md) | [JVM]<br>enum [FioriObjectHeaderStatusLayout](-fiori-object-header-status-layout/index.md) : Enum&lt;[FioriObjectHeaderStatusLayout](-fiori-object-header-status-layout/index.md)&gt; <br>Specify the Status & SubStatus layout. |
| [FioriObjectHeaderStatusType](-fiori-object-header-status-type/index.md) | [JVM]<br>enum [FioriObjectHeaderStatusType](-fiori-object-header-status-type/index.md) : Enum&lt;[FioriObjectHeaderStatusType](-fiori-object-header-status-type/index.md)&gt; <br>Represents the ObjectHeader status type: Neutral, Positive, Critical, Negative. |

## Properties

| Name | Summary |
|---|---|
| [SEPARATOR](-s-e-p-a-r-a-t-o-r.md) | [JVM]<br>const val [SEPARATOR](-s-e-p-a-r-a-t-o-r.md): String |
