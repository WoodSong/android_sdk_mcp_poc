//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[FioriObjectCellData](index.md)

# FioriObjectCellData

data class [FioriObjectCellData](index.md) : [CellCommonData](../-cell-common-data/index.md), Parcelable

#### Parameters

JVM

| | |
|---|---|
| headline | The headline text displayed in FioriObjectCell. |
| annotatedHeadline | The AnnotatedString type headline. |
| avatar | The information to construct the Avatar area, including data and configuration. |
| iconStack | Data of icons displayed in the icon stack area. |
| subheadline | Subheadline text displayed in the subtitle area. |
| annotatedSubheadline | AnnotatedString type subheadline. |
| footnote | Footnote text displayed in the footnote area. |
| annotatedFootnote | AnnotatedString type footnote. |
| description | Description text displayed below the headline and subheadline. |
| tags | Data of the tags list. Tags are small labels displayed below the cell content. |
| avatarStack | Data of avatars list displayed in the avatar stack area. Used to show multiple avatars in the cell. |
| cellClickable | Enable or disable the click event handler of the cell. |
| cellSwipeable | Enable or disable the swipe event handler of the cell. |
| status | Data of status. Status does not display when the cell type is a contact. This parameter is deprecated in favor of statusInfo. |
| subStatus | Data of substatus. Substatus does not display when the cell type is a contact. This parameter is deprecated in favor of subStatusInfo. |
| statusInfo | Data of the status displayed in the status info label. |
| subStatusInfo | Data of the substatus displayed in the substatus info label. |
| attributeIcons | Data of attribute icons. These are icons displayed alongside cell content to represent additional attributes. |
| action | Data and configuration of the action button. If there is more than one action, status, substatus, and attributeIcons will not be displayed. |
| contactActions | List of contact-specific actions. This parameter is deprecated and contact actions have been moved to FioriContactCell. |
| enabled | Indicates if the cell is enabled or disabled. |
| displayReadIndicator | Whether to display the unread indicator before the avatar. |
| displayProcess | Whether to display the process lambda, which will replace the action button. |
| displaySelectBox | Whether to display a select box at the start of the cell for selection purposes. |
| contentDescription | The string to be read by Google TalkBack. If `styles.talkBackEnable` is set to true, every text will be read after this `contentDescription`. If `styles.talkBackEnable` is false, only the `contentDescription` will be read. |
| isSelected | Whether the cell is currently selected in the list. |
| cellType | The type of cell, e.g., OBJECT or CONTACT. This parameter is deprecated and not used in the latest version. |
| ratingElement | Data of the rating element. Represents a rating score for the cell. |
| kpi | Data of the numeric KPI (Key Performance Indicator) displayed in the cell. |
| menuItems | List of menu items available in the cell for overflow actions. Deprecated in favor of fioriMenuItems. |
| fioriMenuItems | List of Fiori-specific menu items for overflow actions. |
| overflowActions | Callback invoked when an overflow action is clicked. Takes a `FioriMenuItem` and an optional index as parameters. |
| labelButton | Data and configuration of the label button inside the cell. |
| rightAccessorySlot | Slot for the right accessory of the cell.Other element in right accessory will not display if this slot is set. |
| block1Slot | Slot for the first block of the cell.Other element in block1 will not display if this slot is set. |
| block2Slot | Slot for the second block of the cell.Other element in block2 will not display if this slot is set. |
| focusable | Indicates whether the cell is focusable or not. If set to true, the cell can receive focus and be interacted with using a keyboard or other input methods. |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [equals](equals.md) | [JVM]<br>open operator override fun [equals](equals.md)(other: Any?): Boolean |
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
| [getOverflowAction](get-overflow-action.md) | [JVM]<br>open override fun [getOverflowAction](get-overflow-action.md)(): ([FioriMenuItem](../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md), Int?) -&gt; Unit?? |
| [getRatingInCell](get-rating-in-cell.md) | [JVM]<br>open override fun [getRatingInCell](get-rating-in-cell.md)(): [RatingElement](../-rating-element/index.md)? |
| [getRightAccessory](get-right-accessory.md) | [JVM]<br>open override fun [getRightAccessory](get-right-accessory.md)(): @Composable() -&gt; Unit? |
| [getStatusInCell](get-status-in-cell.md) | [JVM]<br>open override fun [getStatusInCell](get-status-in-cell.md)(): [FioriObjectCellStatusData](../-fiori-object-cell-status-data/index.md)? |
| [getStatusInfoInCell](get-status-info-in-cell.md) | [JVM]<br>open override fun [getStatusInfoInCell](get-status-info-in-cell.md)(): List&lt;[FioriStatusInfoLabelData](../../com.sap.cloud.mobile.fiori.compose.labels.model/-fiori-status-info-label-data/index.md)&gt;? |
| [getStatusInfoLabel](get-status-info-label.md) | [JVM]<br>open override fun [getStatusInfoLabel](get-status-info-label.md)(): [FioriStatusInfoLabelDataInOC](../-fiori-status-info-label-data-in-o-c/index.md)? |
| [getSubstatusInCell](get-substatus-in-cell.md) | [JVM]<br>open override fun [getSubstatusInCell](get-substatus-in-cell.md)(): [FioriObjectCellStatusData](../-fiori-object-cell-status-data/index.md)? |
| [getSubStatusInfoLabel](get-sub-status-info-label.md) | [JVM]<br>open override fun [getSubStatusInfoLabel](get-sub-status-info-label.md)(): [FioriStatusInfoLabelDataInOC](../-fiori-status-info-label-data-in-o-c/index.md)? |
| [getTagsInCell](get-tags-in-cell.md) | [JVM]<br>open override fun [getTagsInCell](get-tags-in-cell.md)(): List&lt;[FioriTagData](../../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt; |
| [hashCode](hash-code.md) | [JVM]<br>open override fun [hashCode](hash-code.md)(): Int |
| [isSingleLine](is-single-line.md) | [JVM]<br>open override fun [isSingleLine](is-single-line.md)(isTablet: Boolean): Boolean |
| [setDisplayReadIndicator](set-display-read-indicator.md) | [JVM]<br>open override fun [setDisplayReadIndicator](set-display-read-indicator.md)(value: Boolean) |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [action](action.md) | [JVM]<br>val [action](action.md): [Action](../-action/index.md)? = null |
| [annotatedFootnote](annotated-footnote.md) | [JVM]<br>val [annotatedFootnote](annotated-footnote.md): MutableState&lt;AnnotatedString&gt;? = null |
| [annotatedHeadline](annotated-headline.md) | [JVM]<br>val [annotatedHeadline](annotated-headline.md): MutableState&lt;AnnotatedString&gt;? = null |
| [annotatedSubheadline](annotated-subheadline.md) | [JVM]<br>val [annotatedSubheadline](annotated-subheadline.md): MutableState&lt;AnnotatedString&gt;? = null |
| [attributeIcons](attribute-icons.md) | [JVM]<br>val [attributeIcons](attribute-icons.md): [AttributeIcons](../-attribute-icons/index.md)? = null |
| [avatar](avatar.md) | [JVM]<br>open override val [avatar](avatar.md): [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null |
| [avatarStack](avatar-stack.md) | [JVM]<br>val [avatarStack](avatar-stack.md): [FioriAvatarConstruct](../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null |
| [block1Slot](block1-slot.md) | [JVM]<br>var [block1Slot](block1-slot.md): @Composable() -&gt; Unit? |
| [block2Slot](block2-slot.md) | [JVM]<br>var [block2Slot](block2-slot.md): @Composable() -&gt; Unit? |
| [cellClickable](cell-clickable.md) | [JVM]<br>open override val [cellClickable](cell-clickable.md): Boolean = true |
| [cellSwipeable](cell-swipeable.md) | [JVM]<br>val [cellSwipeable](cell-swipeable.md): Boolean = false |
| [cellType](cell-type.md) | [JVM]<br>var [~~cellType~~](cell-type.md): [CellType](../-cell-type/index.md) |
| [contactActions](contact-actions.md) | [JVM]<br>val [~~contactActions~~](contact-actions.md): List&lt;[Action](../-action/index.md)&gt;? = null |
| [contentDescription](content-description.md) | [JVM]<br>open override var [contentDescription](content-description.md): String |
| [description](description.md) | [JVM]<br>val [description](description.md): String? = null |
| [displayProcess](display-process.md) | [JVM]<br>var [displayProcess](display-process.md): MutableState&lt;Boolean&gt; |
| [displayReadIndicator](display-read-indicator.md) | [JVM]<br>var [displayReadIndicator](display-read-indicator.md): MutableState&lt;Boolean&gt; |
| [displaySelectBox](display-select-box.md) | [JVM]<br>open override var [displaySelectBox](display-select-box.md): MutableState&lt;Boolean&gt; |
| [enabled](enabled.md) | [JVM]<br>open override val [enabled](enabled.md): Boolean = true |
| [fioriMenuItems](fiori-menu-items.md) | [JVM]<br>var [fioriMenuItems](fiori-menu-items.md): List&lt;[FioriMenuItem](../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md)&gt;? |
| [focusable](focusable.md) | [JVM]<br>var [focusable](focusable.md): Boolean |
| [footnote](footnote.md) | [JVM]<br>open override val [footnote](footnote.md): String? = null |
| [footnoteMarkdownData](../-cell-common-data/footnote-markdown-data.md) | [JVM]<br>open val [footnoteMarkdownData](../-cell-common-data/footnote-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
| [headline](headline.md) | [JVM]<br>open override val [headline](headline.md): String |
| [headlineMarkdownData](../-cell-common-data/headline-markdown-data.md) | [JVM]<br>open val [headlineMarkdownData](../-cell-common-data/headline-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
| [iconStack](icon-stack.md) | [JVM]<br>var [iconStack](icon-stack.md): List&lt;[IconStackElement](../-icon-stack-element/index.md)&gt;? |
| [isSelected](is-selected.md) | [JVM]<br>open override var [isSelected](is-selected.md): MutableState&lt;Boolean&gt; |
| [kpi](kpi.md) | [JVM]<br>var [kpi](kpi.md): [FioriNumericKpiData](../../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md)? |
| [labelButton](label-button.md) | [JVM]<br>var [labelButton](label-button.md): [LabelButton](../-label-button/index.md)? |
| [menuItems](menu-items.md) | [JVM]<br>var [menuItems](menu-items.md): List&lt;[MenuItem](../-menu-item/index.md)&gt;? |
| [overflowActions](overflow-actions.md) | [JVM]<br>var [overflowActions](overflow-actions.md): ([FioriMenuItem](../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md), Int?) -&gt; Unit?? |
| [progressData](progress-data.md) | [JVM]<br>var [progressData](progress-data.md): [ObjectCellProgressData](../-object-cell-progress-data/index.md) |
| [ratingElement](rating-element.md) | [JVM]<br>var [ratingElement](rating-element.md): [RatingElement](../-rating-element/index.md)? |
| [rightAccessorySlot](right-accessory-slot.md) | [JVM]<br>var [rightAccessorySlot](right-accessory-slot.md): @Composable() -&gt; Unit? |
| [status](status.md) | [JVM]<br>var [~~status~~](status.md): [FioriObjectCellStatusData](../-fiori-object-cell-status-data/index.md)? |
| [statusInfo](status-info.md) | [JVM]<br>var [statusInfo](status-info.md): [FioriStatusInfoLabelDataInOC](../-fiori-status-info-label-data-in-o-c/index.md)? |
| [subheadline](subheadline.md) | [JVM]<br>open override val [subheadline](subheadline.md): String? = null |
| [subheadlineMarkdownData](../-cell-common-data/subheadline-markdown-data.md) | [JVM]<br>open val [subheadlineMarkdownData](../-cell-common-data/subheadline-markdown-data.md): [MarkdownData](../../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-data/index.md) |
| [subStatus](sub-status.md) | [JVM]<br>var [~~subStatus~~](sub-status.md): [FioriObjectCellStatusData](../-fiori-object-cell-status-data/index.md)? |
| [subStatusInfo](sub-status-info.md) | [JVM]<br>var [subStatusInfo](sub-status-info.md): [FioriStatusInfoLabelDataInOC](../-fiori-status-info-label-data-in-o-c/index.md)? |
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): List&lt;[FioriTagData](../../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt; |
