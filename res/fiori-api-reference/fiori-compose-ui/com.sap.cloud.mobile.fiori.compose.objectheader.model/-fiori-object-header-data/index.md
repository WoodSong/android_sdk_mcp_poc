//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectheader.model](../index.md)/[FioriObjectHeaderData](index.md)

# FioriObjectHeaderData

data class [FioriObjectHeaderData](index.md)(var title: String, var detailImage: [FioriAvatarData](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md)? = null, var subtitle: String? = null, var tags: List&lt;[FioriTagData](../../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;? = null, var accessoryKpi: String? = null, var accessoryKpiLabel: String? = null, var status: [FioriObjectHeaderStatusData](../-fiori-object-header-status-data/index.md)? = null, var subStatus: [FioriObjectHeaderStatusData](../-fiori-object-header-status-data/index.md)? = null, var labelItems: List&lt;[FioriObjectHeaderLabelItemData](../-fiori-object-header-label-item-data/index.md)&gt;? = null, var description: String? = null, var avatar: [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null)

Data content of the ObjectHeader page.

#### Parameters

JVM

| | |
|---|---|
| title | The object name and title provide key information and are always required. |
| detailImage | A [FioriAvatarData](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md) that defines the image to visually identify the object. |
| subtitle | A subtitle that provides key information of the object. |
| tags | A list of [FioriTagData](../../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md) that defines the tags row. |
| accessoryKpi | The KPI in accessory information. |
| accessoryKpiLabel | The KPI label in accessory information. |
| status | A [FioriObjectHeaderStatusData](../-fiori-object-header-status-data/index.md) that defines the current status of the object. |
| subStatus | A [FioriObjectHeaderStatusData](../-fiori-object-header-status-data/index.md) that defines the current sub-status of the object. |
| labelItems | A list of [FioriObjectHeaderLabelItemData](../-fiori-object-header-label-item-data/index.md) that defines the icon and label of object attributes. |
| description | A paragraph to describe the object in details. |
| avatar | A [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md) that defines the avatar image to visually identify the object. If you use this property, the [detailImage](detail-image.md) property will be ignored. |

## Constructors

| | |
|---|---|
| [FioriObjectHeaderData](-fiori-object-header-data.md) | [JVM]<br>constructor(title: String, detailImage: [FioriAvatarData](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md)? = null, subtitle: String? = null, tags: List&lt;[FioriTagData](../../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;? = null, accessoryKpi: String? = null, accessoryKpiLabel: String? = null, status: [FioriObjectHeaderStatusData](../-fiori-object-header-status-data/index.md)? = null, subStatus: [FioriObjectHeaderStatusData](../-fiori-object-header-status-data/index.md)? = null, labelItems: List&lt;[FioriObjectHeaderLabelItemData](../-fiori-object-header-label-item-data/index.md)&gt;? = null, description: String? = null, titleMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData(), subtitleMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData(), descriptionMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData(), avatar: [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null)<br>Data content of the ObjectHeader page.<br>constructor(title: String, detailImage: [FioriAvatarData](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md)? = null, subtitle: String? = null, tags: List&lt;[FioriTagData](../../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;? = null, accessoryKpi: String? = null, accessoryKpiLabel: String? = null, status: [FioriObjectHeaderStatusData](../-fiori-object-header-status-data/index.md)? = null, subStatus: [FioriObjectHeaderStatusData](../-fiori-object-header-status-data/index.md)? = null, labelItems: List&lt;[FioriObjectHeaderLabelItemData](../-fiori-object-header-label-item-data/index.md)&gt;? = null, description: String? = null, avatar: [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null) |

## Properties

| Name | Summary |
|---|---|
| [accessoryKpi](accessory-kpi.md) | [JVM]<br>var [accessoryKpi](accessory-kpi.md): String? |
| [accessoryKpiLabel](accessory-kpi-label.md) | [JVM]<br>var [accessoryKpiLabel](accessory-kpi-label.md): String? |
| [avatar](avatar.md) | [JVM]<br>var [avatar](avatar.md): [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? |
| [description](description.md) | [JVM]<br>var [description](description.md): String? |
| [descriptionMarkdownData](description-markdown-data.md) | [JVM]<br>var [descriptionMarkdownData](description-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
| [detailImage](detail-image.md) | [JVM]<br>var [detailImage](detail-image.md): [FioriAvatarData](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-data/index.md)? |
| [labelItems](label-items.md) | [JVM]<br>var [labelItems](label-items.md): List&lt;[FioriObjectHeaderLabelItemData](../-fiori-object-header-label-item-data/index.md)&gt;? |
| [status](status.md) | [JVM]<br>var [status](status.md): [FioriObjectHeaderStatusData](../-fiori-object-header-status-data/index.md)? |
| [subStatus](sub-status.md) | [JVM]<br>var [subStatus](sub-status.md): [FioriObjectHeaderStatusData](../-fiori-object-header-status-data/index.md)? |
| [subtitle](subtitle.md) | [JVM]<br>var [subtitle](subtitle.md): String? |
| [subtitleMarkdownData](subtitle-markdown-data.md) | [JVM]<br>var [subtitleMarkdownData](subtitle-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
| [tags](tags.md) | [JVM]<br>var [tags](tags.md): List&lt;[FioriTagData](../../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;? |
| [title](title.md) | [JVM]<br>var [title](title.md): String |
| [titleMarkdownData](title-markdown-data.md) | [JVM]<br>var [titleMarkdownData](title-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
