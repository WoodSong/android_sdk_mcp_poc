//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.cardcell.model](../index.md)/[FioriCardCellData](index.md)/[FioriCardCellData](-fiori-card-cell-data.md)

# FioriCardCellData

[JVM]\
constructor(headline: String = &quot;&quot;, avatar: [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null, subheadline: String? = null, footnote: String? = null, cellClickable: Boolean = true, enabled: Boolean = true, isSelected: MutableState&lt;Boolean&gt; = mutableStateOf(false), contentDescription: String = &quot;&quot;, displaySelectBox: MutableState&lt;Boolean&gt; = mutableStateOf(false), iconActions: List&lt;[Action](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-action/index.md)&gt;? = null, labelButton: [LabelButton](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-label-button/index.md)? = null, statusInfo: List&lt;[FioriStatusInfoLabelData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md)&gt;? = null, kpi: [FioriNumericKpiData](../../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md)? = null, menuItems: List&lt;[MenuItem](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-menu-item/index.md)&gt;? = null, headlineMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData(), subheadlineMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData(), footnoteMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData(), rightAccessorySlot: @Composable() -&gt; Unit? = null)

#### Parameters

JVM

| | |
|---|---|
| headline | The headline text displayed in the cell. |
| avatar | Data related to the avatar image in the cell. |
| subheadline | The subheadline text displayed in the cell's subtitle area. |
| footnote | The footnote text displayed in the cell's footnote area. |
| cellClickable | Indicates whether the cell can be clicked or not. |
| enabled | Indicates whether the cell is enabled or disabled. |
| isSelected | Indicates if this cell is selected in a list. |
| contentDescription | The string to be read by screen readers (e.g., TalkBack). If `styles.talkBackEnable` is set to true, all text will be read after this `contentDescription`. If set to false, only `contentDescription` will be read. |
| displaySelectBox | Indicates whether to display a select box. |
| iconActions | Data and configuration for icon actions. |
| labelButton | Data related to label button. |
| statusInfo | Data related to status information displayed in the cell. |
| kpi | Data related to the Numeric Key Performance Indicator (KPI). |
| menuItems | Data related to the overflow menu items. |
| headlineMarkdownData | an object of [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) which configures markdown functionalities for the headline. |
| subheadlineMarkdownData | an object of [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) which configures markdown functionalities for the subheadline. |
| footnoteMarkdownData | an object of [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) which configures markdown functionalities for the footnote. |
| rightAccessorySlot | Slot for the right accessory of the cell.Other element in right accessory will not display if this slot is set. |
