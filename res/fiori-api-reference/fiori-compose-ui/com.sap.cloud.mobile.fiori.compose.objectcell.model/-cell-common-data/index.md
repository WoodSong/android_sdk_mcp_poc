//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[CellCommonData](index.md)

# CellCommonData

interface [CellCommonData](index.md)

#### Inheritors

| |
|---|
| [FioriCardCellData](../../com.sap.cloud.mobile.fiori.compose.cardcell.model/-fiori-card-cell-data/index.md) |
| [FioriContactCellData](../-fiori-contact-cell-data/index.md) |
| [FioriObjectCellData](../-fiori-object-cell-data/index.md) |

## Functions

| Name | Summary |
|---|---|
| [getActionInCell](get-action-in-cell.md) | [JVM]<br>abstract fun [getActionInCell](get-action-in-cell.md)(): [Action](../-action/index.md)? |
| [getAnnotatedFootnoteInCell](get-annotated-footnote-in-cell.md) | [JVM]<br>abstract fun [getAnnotatedFootnoteInCell](get-annotated-footnote-in-cell.md)(): MutableState&lt;AnnotatedString&gt;? |
| [getAnnotatedHeadlineInCell](get-annotated-headline-in-cell.md) | [JVM]<br>abstract fun [getAnnotatedHeadlineInCell](get-annotated-headline-in-cell.md)(): MutableState&lt;AnnotatedString&gt;? |
| [getAnnotatedSubheadlineInCell](get-annotated-subheadline-in-cell.md) | [JVM]<br>abstract fun [getAnnotatedSubheadlineInCell](get-annotated-subheadline-in-cell.md)(): MutableState&lt;AnnotatedString&gt;? |
| [getAttributeIconsInCell](get-attribute-icons-in-cell.md) | [JVM]<br>abstract fun [getAttributeIconsInCell](get-attribute-icons-in-cell.md)(): [AttributeIcons](../-attribute-icons/index.md)? |
| [getAvatarStackInCell](get-avatar-stack-in-cell.md) | [JVM]<br>abstract fun [getAvatarStackInCell](get-avatar-stack-in-cell.md)(): [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? |
| [getBlock1](get-block1.md) | [JVM]<br>abstract fun [getBlock1](get-block1.md)(): @Composable() -&gt; Unit? |
| [getBlock2](get-block2.md) | [JVM]<br>abstract fun [getBlock2](get-block2.md)(): @Composable() -&gt; Unit? |
| [getDescriptionInCell](get-description-in-cell.md) | [JVM]<br>abstract fun [getDescriptionInCell](get-description-in-cell.md)(): String? |
| [getDisplayProcessStateInCell](get-display-process-state-in-cell.md) | [JVM]<br>abstract fun [getDisplayProcessStateInCell](get-display-process-state-in-cell.md)(): Boolean |
| [getDisplayReadIndicatorInCell](get-display-read-indicator-in-cell.md) | [JVM]<br>abstract fun [getDisplayReadIndicatorInCell](get-display-read-indicator-in-cell.md)(): Boolean |
| [getFioriMenuItemInCell](get-fiori-menu-item-in-cell.md) | [JVM]<br>abstract fun [getFioriMenuItemInCell](get-fiori-menu-item-in-cell.md)(): List&lt;[FioriMenuItem](../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md)&gt;? |
| [getIconActionsInCell](get-icon-actions-in-cell.md) | [JVM]<br>abstract fun [getIconActionsInCell](get-icon-actions-in-cell.md)(): List&lt;[Action](../-action/index.md)&gt;? |
| [getIconStackInCell](get-icon-stack-in-cell.md) | [JVM]<br>abstract fun [getIconStackInCell](get-icon-stack-in-cell.md)(): List&lt;[IconStackElement](../-icon-stack-element/index.md)&gt;? |
| [getIsReadInCell](get-is-read-in-cell.md) | [JVM]<br>abstract fun [getIsReadInCell](get-is-read-in-cell.md)(): Boolean |
| [getKpiInCell](get-kpi-in-cell.md) | [JVM]<br>abstract fun [getKpiInCell](get-kpi-in-cell.md)(): [FioriNumericKpiData](../../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md)? |
| [getLabelButtonInCell](get-label-button-in-cell.md) | [JVM]<br>abstract fun [getLabelButtonInCell](get-label-button-in-cell.md)(): [LabelButton](../-label-button/index.md)? |
| [getMenuItemsInCell](get-menu-items-in-cell.md) | [JVM]<br>abstract fun [getMenuItemsInCell](get-menu-items-in-cell.md)(): List&lt;[MenuItem](../-menu-item/index.md)&gt;? |
| [getOverflowAction](get-overflow-action.md) | [JVM]<br>abstract fun [getOverflowAction](get-overflow-action.md)(): ([FioriMenuItem](../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md), Int?) -&gt; Unit?? |
| [getRatingInCell](get-rating-in-cell.md) | [JVM]<br>abstract fun [getRatingInCell](get-rating-in-cell.md)(): [RatingElement](../-rating-element/index.md)? |
| [getRightAccessory](get-right-accessory.md) | [JVM]<br>abstract fun [getRightAccessory](get-right-accessory.md)(): @Composable() -&gt; Unit? |
| [getStatusInCell](get-status-in-cell.md) | [JVM]<br>abstract fun [getStatusInCell](get-status-in-cell.md)(): [FioriObjectCellStatusData](../-fiori-object-cell-status-data/index.md)? |
| [getStatusInfoInCell](get-status-info-in-cell.md) | [JVM]<br>abstract fun [getStatusInfoInCell](get-status-info-in-cell.md)(): List&lt;[FioriStatusInfoLabelData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md)&gt;? |
| [getStatusInfoLabel](get-status-info-label.md) | [JVM]<br>abstract fun [getStatusInfoLabel](get-status-info-label.md)(): [FioriStatusInfoLabelDataInOC](../-fiori-status-info-label-data-in-o-c/index.md)? |
| [getSubstatusInCell](get-substatus-in-cell.md) | [JVM]<br>abstract fun [getSubstatusInCell](get-substatus-in-cell.md)(): [FioriObjectCellStatusData](../-fiori-object-cell-status-data/index.md)? |
| [getSubStatusInfoLabel](get-sub-status-info-label.md) | [JVM]<br>abstract fun [getSubStatusInfoLabel](get-sub-status-info-label.md)(): [FioriStatusInfoLabelDataInOC](../-fiori-status-info-label-data-in-o-c/index.md)? |
| [getTagsInCell](get-tags-in-cell.md) | [JVM]<br>abstract fun [getTagsInCell](get-tags-in-cell.md)(): List&lt;[FioriTagData](../../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;? |
| [isSingleLine](is-single-line.md) | [JVM]<br>abstract fun [isSingleLine](is-single-line.md)(isTablet: Boolean): Boolean |
| [setDisplayReadIndicator](set-display-read-indicator.md) | [JVM]<br>abstract fun [setDisplayReadIndicator](set-display-read-indicator.md)(value: Boolean) |

## Properties

| Name | Summary |
|---|---|
| [avatar](avatar.md) | [JVM]<br>abstract val [avatar](avatar.md): [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? |
| [cellClickable](cell-clickable.md) | [JVM]<br>abstract val [cellClickable](cell-clickable.md): Boolean |
| [contentDescription](content-description.md) | [JVM]<br>abstract var [contentDescription](content-description.md): String |
| [displaySelectBox](display-select-box.md) | [JVM]<br>abstract var [displaySelectBox](display-select-box.md): MutableState&lt;Boolean&gt; |
| [enabled](enabled.md) | [JVM]<br>abstract val [enabled](enabled.md): Boolean |
| [footnote](footnote.md) | [JVM]<br>abstract val [footnote](footnote.md): String? |
| [footnoteMarkdownData](footnote-markdown-data.md) | [JVM]<br>open val [footnoteMarkdownData](footnote-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
| [headline](headline.md) | [JVM]<br>abstract val [headline](headline.md): String |
| [headlineMarkdownData](headline-markdown-data.md) | [JVM]<br>open val [headlineMarkdownData](headline-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
| [isSelected](is-selected.md) | [JVM]<br>abstract var [isSelected](is-selected.md): MutableState&lt;Boolean&gt; |
| [subheadline](subheadline.md) | [JVM]<br>abstract val [subheadline](subheadline.md): String? |
| [subheadlineMarkdownData](subheadline-markdown-data.md) | [JVM]<br>open val [subheadlineMarkdownData](subheadline-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
