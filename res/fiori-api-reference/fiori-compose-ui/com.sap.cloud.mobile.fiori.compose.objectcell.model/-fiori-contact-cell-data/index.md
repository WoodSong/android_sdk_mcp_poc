//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[FioriContactCellData](index.md)

# FioriContactCellData

data class [FioriContactCellData](index.md) : [CellCommonData](../-cell-common-data/index.md)

#### Parameters

JVM

| | |
|---|---|
| headline | The headline text displayed in FioriContactCell. |
| annotatedHeadline | The AnnotatedString type headline. |
| avatar | The information to construct the Avatar area, including data and configuration. |
| subheadline | The subheadline text displayed in the subtitle area. |
| annotatedSubheadline | The AnnotatedString type subheadline. |
| footnote | The footnote text displayed in the footnote area. |
| annotatedFootnote | The AnnotatedString type footnote. |
| contactActions | Contact actions work when the cellType is a contact cell. |
| cellClickable | Enable or disable the click event handler of the cell. |
| cellSwipeable | Enable or disable the swipe event handler of the cell. |
| enabled | The object's enable/disable status. |
| isSelected | Identify if this cell is selected in the list. |
| contentDescription | The string to be read by Google TalkBack. If `styles.talkBackEnable` is set to true, then every text will be read after this `contentDescription`.     If `styles.talkBackEnable` is set to false, then only the `contentDescription` will be read. |
| displaySelectBox | Display the select box at the start of the cell. |

## Constructors

| | |
|---|---|
| [FioriContactCellData](-fiori-contact-cell-data.md) | [JVM]<br>constructor(headline: String = &quot;&quot;, avatar: [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null, subheadline: String? = null, footnote: String? = null, contactActions: List&lt;[Action](../-action/index.md)&gt;? = null, cellClickable: Boolean = true, cellSwipeable: Boolean = false, enabled: Boolean = true, isSelected: MutableState&lt;Boolean&gt; = mutableStateOf(false), contentDescription: String = &quot;&quot;, displaySelectBox: MutableState&lt;Boolean&gt; = mutableStateOf(false), focusable: Boolean = true) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) |

## Functions

| Name | Summary |
|---|---|
| [getActionInCell](get-action-in-cell.md) | [JVM]<br>open override fun [getActionInCell](get-action-in-cell.md)(): [Action](../-action/index.md)? |
| [getAnnotatedFootnoteInCell](get-annotated-footnote-in-cell.md) | [JVM]<br>open override fun [getAnnotatedFootnoteInCell](get-annotated-footnote-in-cell.md)(): MutableState&lt;AnnotatedString&gt;? |
| [getAnnotatedHeadlineInCell](get-annotated-headline-in-cell.md) | [JVM]<br>open override fun [getAnnotatedHeadlineInCell](get-annotated-headline-in-cell.md)(): MutableState&lt;AnnotatedString&gt;? |
| [getAnnotatedSubheadlineInCell](get-annotated-subheadline-in-cell.md) | [JVM]<br>open override fun [getAnnotatedSubheadlineInCell](get-annotated-subheadline-in-cell.md)(): MutableState&lt;AnnotatedString&gt;? |
| [getAttributeIconsInCell](get-attribute-icons-in-cell.md) | [JVM]<br>open override fun [getAttributeIconsInCell](get-attribute-icons-in-cell.md)(): [AttributeIcons](../-attribute-icons/index.md)? |
| [getAvatarStackInCell](get-avatar-stack-in-cell.md) | [JVM]<br>open override fun [getAvatarStackInCell](get-avatar-stack-in-cell.md)(): [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? |
| [getBlock1](get-block1.md) | [JVM]<br>open override fun [getBlock1](get-block1.md)(): @Composable() -&gt; Unit? |
| [getBlock2](get-block2.md) | [JVM]<br>open override fun [getBlock2](get-block2.md)(): @Composable() -&gt; Unit? |
| [getDescriptionInCell](get-description-in-cell.md) | [JVM]<br>open override fun [getDescriptionInCell](get-description-in-cell.md)(): String? |
| [getDisplayProcessStateInCell](get-display-process-state-in-cell.md) | [JVM]<br>open override fun [getDisplayProcessStateInCell](get-display-process-state-in-cell.md)(): Boolean |
| [getDisplayReadIndicatorInCell](get-display-read-indicator-in-cell.md) | [JVM]<br>open override fun [getDisplayReadIndicatorInCell](get-display-read-indicator-in-cell.md)(): Boolean |
| [getFioriMenuItemInCell](get-fiori-menu-item-in-cell.md) | [JVM]<br>open override fun [getFioriMenuItemInCell](get-fiori-menu-item-in-cell.md)(): List&lt;[FioriMenuItem](../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md)&gt;? |
| [getIconActionsInCell](get-icon-actions-in-cell.md) | [JVM]<br>open override fun [getIconActionsInCell](get-icon-actions-in-cell.md)(): List&lt;[Action](../-action/index.md)&gt;? |
| [getIconStackInCell](get-icon-stack-in-cell.md) | [JVM]<br>open override fun [getIconStackInCell](get-icon-stack-in-cell.md)(): List&lt;[IconStackElement](../-icon-stack-element/index.md)&gt;? |
| [getIsReadInCell](get-is-read-in-cell.md) | [JVM]<br>open override fun [getIsReadInCell](get-is-read-in-cell.md)(): Boolean |
| [getKpiInCell](get-kpi-in-cell.md) | [JVM]<br>open override fun [getKpiInCell](get-kpi-in-cell.md)(): [FioriNumericKpiData](../../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md)? |
| [getLabelButtonInCell](get-label-button-in-cell.md) | [JVM]<br>open override fun [getLabelButtonInCell](get-label-button-in-cell.md)(): [LabelButton](../-label-button/index.md)? |
| [getMenuItemsInCell](get-menu-items-in-cell.md) | [JVM]<br>open override fun [getMenuItemsInCell](get-menu-items-in-cell.md)(): List&lt;[MenuItem](../-menu-item/index.md)&gt;? |
| [getOverflowAction](get-overflow-action.md) | [JVM]<br>open override fun [getOverflowAction](get-overflow-action.md)(): ([FioriMenuItem](../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md), Int?) -&gt; Unit? |
| [getRatingInCell](get-rating-in-cell.md) | [JVM]<br>open override fun [getRatingInCell](get-rating-in-cell.md)(): [RatingElement](../-rating-element/index.md)? |
| [getRightAccessory](get-right-accessory.md) | [JVM]<br>open override fun [getRightAccessory](get-right-accessory.md)(): @Composable() -&gt; Unit? |
| [getStatusInCell](get-status-in-cell.md) | [JVM]<br>open override fun [getStatusInCell](get-status-in-cell.md)(): [FioriObjectCellStatusData](../-fiori-object-cell-status-data/index.md)? |
| [getStatusInfoInCell](get-status-info-in-cell.md) | [JVM]<br>open override fun [getStatusInfoInCell](get-status-info-in-cell.md)(): List&lt;[FioriStatusInfoLabelData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md)&gt;? |
| [getStatusInfoLabel](get-status-info-label.md) | [JVM]<br>open override fun [getStatusInfoLabel](get-status-info-label.md)(): [FioriStatusInfoLabelDataInOC](../-fiori-status-info-label-data-in-o-c/index.md)? |
| [getSubstatusInCell](get-substatus-in-cell.md) | [JVM]<br>open override fun [getSubstatusInCell](get-substatus-in-cell.md)(): [FioriObjectCellStatusData](../-fiori-object-cell-status-data/index.md)? |
| [getSubStatusInfoLabel](get-sub-status-info-label.md) | [JVM]<br>open override fun [getSubStatusInfoLabel](get-sub-status-info-label.md)(): [FioriStatusInfoLabelDataInOC](../-fiori-status-info-label-data-in-o-c/index.md)? |
| [getTagsInCell](get-tags-in-cell.md) | [JVM]<br>open override fun [getTagsInCell](get-tags-in-cell.md)(): List&lt;[FioriTagData](../../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;? |
| [isSingleLine](is-single-line.md) | [JVM]<br>open override fun [isSingleLine](is-single-line.md)(isTablet: Boolean): Boolean |
| [setDisplayReadIndicator](set-display-read-indicator.md) | [JVM]<br>open override fun [setDisplayReadIndicator](set-display-read-indicator.md)(value: Boolean) |

## Properties

| Name | Summary |
|---|---|
| [annotatedFootnote](annotated-footnote.md) | [JVM]<br>val [annotatedFootnote](annotated-footnote.md): MutableState&lt;AnnotatedString&gt;? = null |
| [annotatedHeadline](annotated-headline.md) | [JVM]<br>val [annotatedHeadline](annotated-headline.md): MutableState&lt;AnnotatedString&gt;? = null |
| [annotatedSubheadline](annotated-subheadline.md) | [JVM]<br>val [annotatedSubheadline](annotated-subheadline.md): MutableState&lt;AnnotatedString&gt;? = null |
| [avatar](avatar.md) | [JVM]<br>open override val [avatar](avatar.md): [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null |
| [cellClickable](cell-clickable.md) | [JVM]<br>open override val [cellClickable](cell-clickable.md): Boolean = true |
| [cellSwipeable](cell-swipeable.md) | [JVM]<br>val [cellSwipeable](cell-swipeable.md): Boolean = false |
| [contactActions](contact-actions.md) | [JVM]<br>val [contactActions](contact-actions.md): List&lt;[Action](../-action/index.md)&gt;? = null |
| [contentDescription](content-description.md) | [JVM]<br>open override var [contentDescription](content-description.md): String |
| [displaySelectBox](display-select-box.md) | [JVM]<br>open override var [displaySelectBox](display-select-box.md): MutableState&lt;Boolean&gt; |
| [enabled](enabled.md) | [JVM]<br>open override val [enabled](enabled.md): Boolean = true |
| [focusable](focusable.md) | [JVM]<br>val [focusable](focusable.md): Boolean = true |
| [footnote](footnote.md) | [JVM]<br>open override val [footnote](footnote.md): String? = null |
| [footnoteMarkdownData](../-cell-common-data/footnote-markdown-data.md) | [JVM]<br>open val [footnoteMarkdownData](../-cell-common-data/footnote-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
| [headline](headline.md) | [JVM]<br>open override val [headline](headline.md): String |
| [headlineMarkdownData](../-cell-common-data/headline-markdown-data.md) | [JVM]<br>open val [headlineMarkdownData](../-cell-common-data/headline-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
| [isSelected](is-selected.md) | [JVM]<br>open override var [isSelected](is-selected.md): MutableState&lt;Boolean&gt; |
| [subheadline](subheadline.md) | [JVM]<br>open override val [subheadline](subheadline.md): String? = null |
| [subheadlineMarkdownData](../-cell-common-data/subheadline-markdown-data.md) | [JVM]<br>open val [subheadlineMarkdownData](../-cell-common-data/subheadline-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
