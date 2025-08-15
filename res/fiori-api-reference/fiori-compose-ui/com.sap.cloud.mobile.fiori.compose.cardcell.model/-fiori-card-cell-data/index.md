//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.cardcell.model](../index.md)/[FioriCardCellData](index.md)

# FioriCardCellData

data class [FioriCardCellData](index.md)(val headline: String = &quot;&quot;, val avatar: [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null, val subheadline: String? = null, val footnote: String? = null, var cellClickable: Boolean = true, var enabled: Boolean = true, var isSelected: MutableState&lt;Boolean&gt; = mutableStateOf(false), var contentDescription: String = &quot;&quot;, var displaySelectBox: MutableState&lt;Boolean&gt; = mutableStateOf(false), val iconActions: List&lt;[Action](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-action/index.md)&gt;? = null, val labelButton: [LabelButton](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-label-button/index.md)? = null, var statusInfo: List&lt;[FioriStatusInfoLabelData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md)&gt;? = null, var kpi: [FioriNumericKpiData](../../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md)? = null, val menuItems: List&lt;[MenuItem](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-menu-item/index.md)&gt;? = null, val headlineMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData(), val subheadlineMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData(), val footnoteMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData(), var rightAccessorySlot: @Composable() -&gt; Unit? = null) : [CellCommonData](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-cell-common-data/index.md)

Data class representing a Fiori Card Cell.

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

## Constructors

| | |
|---|---|
| [FioriCardCellData](-fiori-card-cell-data.md) | [JVM]<br>constructor(headline: String = &quot;&quot;, avatar: [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null, subheadline: String? = null, footnote: String? = null, cellClickable: Boolean = true, enabled: Boolean = true, isSelected: MutableState&lt;Boolean&gt; = mutableStateOf(false), contentDescription: String = &quot;&quot;, displaySelectBox: MutableState&lt;Boolean&gt; = mutableStateOf(false), iconActions: List&lt;[Action](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-action/index.md)&gt;? = null, labelButton: [LabelButton](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-label-button/index.md)? = null, statusInfo: List&lt;[FioriStatusInfoLabelData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md)&gt;? = null, kpi: [FioriNumericKpiData](../../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md)? = null, menuItems: List&lt;[MenuItem](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-menu-item/index.md)&gt;? = null, headlineMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData(), subheadlineMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData(), footnoteMarkdownData: [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) = MarkdownData(), rightAccessorySlot: @Composable() -&gt; Unit? = null) |

## Functions

| Name | Summary |
|---|---|
| [getActionInCell](get-action-in-cell.md) | [JVM]<br>open override fun [getActionInCell](get-action-in-cell.md)(): [Action](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-action/index.md)? |
| [getAnnotatedFootnoteInCell](get-annotated-footnote-in-cell.md) | [JVM]<br>open override fun [getAnnotatedFootnoteInCell](get-annotated-footnote-in-cell.md)(): MutableState&lt;AnnotatedString&gt;? |
| [getAnnotatedHeadlineInCell](get-annotated-headline-in-cell.md) | [JVM]<br>open override fun [getAnnotatedHeadlineInCell](get-annotated-headline-in-cell.md)(): MutableState&lt;AnnotatedString&gt;? |
| [getAnnotatedSubheadlineInCell](get-annotated-subheadline-in-cell.md) | [JVM]<br>open override fun [getAnnotatedSubheadlineInCell](get-annotated-subheadline-in-cell.md)(): MutableState&lt;AnnotatedString&gt;? |
| [getAttributeIconsInCell](get-attribute-icons-in-cell.md) | [JVM]<br>open override fun [getAttributeIconsInCell](get-attribute-icons-in-cell.md)(): [AttributeIcons](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-attribute-icons/index.md)? |
| [getAvatarStackInCell](get-avatar-stack-in-cell.md) | [JVM]<br>open override fun [getAvatarStackInCell](get-avatar-stack-in-cell.md)(): [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? |
| [getBlock1](get-block1.md) | [JVM]<br>open override fun [getBlock1](get-block1.md)(): @Composable() -&gt; Unit? |
| [getBlock2](get-block2.md) | [JVM]<br>open override fun [getBlock2](get-block2.md)(): @Composable() -&gt; Unit? |
| [getDescriptionInCell](get-description-in-cell.md) | [JVM]<br>open override fun [getDescriptionInCell](get-description-in-cell.md)(): String? |
| [getDisplayProcessStateInCell](get-display-process-state-in-cell.md) | [JVM]<br>open override fun [getDisplayProcessStateInCell](get-display-process-state-in-cell.md)(): Boolean |
| [getDisplayReadIndicatorInCell](get-display-read-indicator-in-cell.md) | [JVM]<br>open override fun [getDisplayReadIndicatorInCell](get-display-read-indicator-in-cell.md)(): Boolean |
| [getFioriMenuItemInCell](get-fiori-menu-item-in-cell.md) | [JVM]<br>open override fun [getFioriMenuItemInCell](get-fiori-menu-item-in-cell.md)(): List&lt;[FioriMenuItem](../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md)&gt;? |
| [getIconActionsInCell](get-icon-actions-in-cell.md) | [JVM]<br>open override fun [getIconActionsInCell](get-icon-actions-in-cell.md)(): List&lt;[Action](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-action/index.md)&gt;? |
| [getIconStackInCell](get-icon-stack-in-cell.md) | [JVM]<br>open override fun [getIconStackInCell](get-icon-stack-in-cell.md)(): List&lt;[IconStackElement](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-icon-stack-element/index.md)&gt;? |
| [getIsReadInCell](get-is-read-in-cell.md) | [JVM]<br>open override fun [getIsReadInCell](get-is-read-in-cell.md)(): Boolean |
| [getKpiInCell](get-kpi-in-cell.md) | [JVM]<br>open override fun [getKpiInCell](get-kpi-in-cell.md)(): [FioriNumericKpiData](../../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md)? |
| [getLabelButtonInCell](get-label-button-in-cell.md) | [JVM]<br>open override fun [getLabelButtonInCell](get-label-button-in-cell.md)(): [LabelButton](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-label-button/index.md)? |
| [getMenuItemsInCell](get-menu-items-in-cell.md) | [JVM]<br>open override fun [getMenuItemsInCell](get-menu-items-in-cell.md)(): List&lt;[MenuItem](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-menu-item/index.md)&gt;? |
| [getOverflowAction](get-overflow-action.md) | [JVM]<br>open override fun [getOverflowAction](get-overflow-action.md)(): ([FioriMenuItem](../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md), Int?) -&gt; Unit? |
| [getRatingInCell](get-rating-in-cell.md) | [JVM]<br>open override fun [getRatingInCell](get-rating-in-cell.md)(): [RatingElement](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-rating-element/index.md)? |
| [getRightAccessory](get-right-accessory.md) | [JVM]<br>open override fun [getRightAccessory](get-right-accessory.md)(): @Composable() -&gt; Unit? |
| [getStatusInCell](get-status-in-cell.md) | [JVM]<br>open override fun [getStatusInCell](get-status-in-cell.md)(): [FioriObjectCellStatusData](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-object-cell-status-data/index.md)? |
| [getStatusInfoInCell](get-status-info-in-cell.md) | [JVM]<br>open override fun [getStatusInfoInCell](get-status-info-in-cell.md)(): List&lt;[FioriStatusInfoLabelData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md)&gt;? |
| [getStatusInfoLabel](get-status-info-label.md) | [JVM]<br>open override fun [getStatusInfoLabel](get-status-info-label.md)(): [FioriStatusInfoLabelDataInOC](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-status-info-label-data-in-o-c/index.md)? |
| [getSubstatusInCell](get-substatus-in-cell.md) | [JVM]<br>open override fun [getSubstatusInCell](get-substatus-in-cell.md)(): [FioriObjectCellStatusData](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-object-cell-status-data/index.md)? |
| [getSubStatusInfoLabel](get-sub-status-info-label.md) | [JVM]<br>open override fun [getSubStatusInfoLabel](get-sub-status-info-label.md)(): [FioriStatusInfoLabelDataInOC](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-status-info-label-data-in-o-c/index.md)? |
| [getTagsInCell](get-tags-in-cell.md) | [JVM]<br>open override fun [getTagsInCell](get-tags-in-cell.md)(): List&lt;[FioriTagData](../../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;? |
| [isSingleLine](is-single-line.md) | [JVM]<br>open override fun [isSingleLine](is-single-line.md)(isTablet: Boolean): Boolean |
| [setDisplayReadIndicator](set-display-read-indicator.md) | [JVM]<br>open override fun [setDisplayReadIndicator](set-display-read-indicator.md)(value: Boolean) |

## Properties

| Name | Summary |
|---|---|
| [avatar](avatar.md) | [JVM]<br>open override val [avatar](avatar.md): [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null |
| [cellClickable](cell-clickable.md) | [JVM]<br>open override var [cellClickable](cell-clickable.md): Boolean |
| [contentDescription](content-description.md) | [JVM]<br>open override var [contentDescription](content-description.md): String |
| [displaySelectBox](display-select-box.md) | [JVM]<br>open override var [displaySelectBox](display-select-box.md): MutableState&lt;Boolean&gt; |
| [enabled](enabled.md) | [JVM]<br>open override var [enabled](enabled.md): Boolean |
| [footnote](footnote.md) | [JVM]<br>open override val [footnote](footnote.md): String? = null |
| [footnoteMarkdownData](footnote-markdown-data.md) | [JVM]<br>open override val [footnoteMarkdownData](footnote-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
| [headline](headline.md) | [JVM]<br>open override val [headline](headline.md): String |
| [headlineMarkdownData](headline-markdown-data.md) | [JVM]<br>open override val [headlineMarkdownData](headline-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
| [iconActions](icon-actions.md) | [JVM]<br>val [iconActions](icon-actions.md): List&lt;[Action](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-action/index.md)&gt;? = null |
| [isSelected](is-selected.md) | [JVM]<br>open override var [isSelected](is-selected.md): MutableState&lt;Boolean&gt; |
| [kpi](kpi.md) | [JVM]<br>var [kpi](kpi.md): [FioriNumericKpiData](../../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md)? |
| [labelButton](label-button.md) | [JVM]<br>val [labelButton](label-button.md): [LabelButton](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-label-button/index.md)? = null |
| [menuItems](menu-items.md) | [JVM]<br>val [menuItems](menu-items.md): List&lt;[MenuItem](../../com.sap.cloud.mobile.fiori.compose.objectcell.model/-menu-item/index.md)&gt;? = null |
| [rightAccessorySlot](right-accessory-slot.md) | [JVM]<br>var [rightAccessorySlot](right-accessory-slot.md): @Composable() -&gt; Unit? |
| [statusInfo](status-info.md) | [JVM]<br>var [statusInfo](status-info.md): List&lt;[FioriStatusInfoLabelData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md)&gt;? |
| [subheadline](subheadline.md) | [JVM]<br>open override val [subheadline](subheadline.md): String? = null |
| [subheadlineMarkdownData](subheadline-markdown-data.md) | [JVM]<br>open override val [subheadlineMarkdownData](subheadline-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
