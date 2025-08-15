//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../../index.md)/[FioriObjectCellData](../index.md)/[Builder](index.md)

# Builder

[JVM]\
class [Builder](index.md)

## Constructors

| | |
|---|---|
| [Builder](-builder.md) | [JVM]<br>constructor() |

## Functions

| Name | Summary |
|---|---|
| [build](build.md) | [JVM]<br>fun [build](build.md)(): [FioriObjectCellData](../index.md) |
| [setAction](set-action.md) | [JVM]<br>fun [setAction](set-action.md)(action: [Action](../../-action/index.md)?): [FioriObjectCellData.Builder](index.md)<br>Set the Action to Fiori Object Cell,this Action on the right end of Fiori Object Cell |
| [setAnnotatedFootnote](set-annotated-footnote.md) | [JVM]<br>fun [setAnnotatedFootnote](set-annotated-footnote.md)(annotatedFootnote: MutableState&lt;AnnotatedString&gt;?): [FioriObjectCellData.Builder](index.md)<br>Set the AnnotatedString type Footnote to Fiori Object Cell. User can define the display line number by `FioriObjectCellDefaults.styles(footnoteDisplayLineMaxNumber)`. |
| [setAnnotatedHeadline](set-annotated-headline.md) | [JVM]<br>fun [setAnnotatedHeadline](set-annotated-headline.md)(annotatedHeadline: MutableState&lt;AnnotatedString&gt;?): [FioriObjectCellData.Builder](index.md)<br>Set the AnnotatedString type headline to Fiori Object Cell, Please don't set both headline and annotatedHeadline |
| [setAnnotatedSubheadline](set-annotated-subheadline.md) | [JVM]<br>fun [setAnnotatedSubheadline](set-annotated-subheadline.md)(annotatedSubheadline: MutableState&lt;AnnotatedString&gt;?): [FioriObjectCellData.Builder](index.md)<br>Set the AnnotatedString type Subheadline to Fiori Object Cell. User can define the display line number by `FioriObjectCellDefaults.styles(subheadlineDisplayLineMaxNumber)`. |
| [setAttributeIcons](set-attribute-icons.md) | [JVM]<br>fun [setAttributeIcons](set-attribute-icons.md)(attributeIcons: [AttributeIcons](../../-attribute-icons/index.md)?): [FioriObjectCellData.Builder](index.md)<br>Set the attribute icons to Fiori Object Cell. |
| [setAvatar](set-avatar.md) | [JVM]<br>fun [setAvatar](set-avatar.md)(avatar: [FioriAvatarConstruct](../../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)?): [FioriObjectCellData.Builder](index.md)<br>Set the Avatar to Fiori Object Cell,this Avatar displays next to headline |
| [setAvatarStack](set-avatar-stack.md) | [JVM]<br>fun [setAvatarStack](set-avatar-stack.md)(avatarStack: [FioriAvatarConstruct](../../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)?): [FioriObjectCellData.Builder](index.md)<br>Set the avatar stack to Fiori Object Cell. The FioriAvatarType of the avatar stack is GROUP. |
| [setBlock1](set-block1.md) | [JVM]<br>fun [setBlock1](set-block1.md)(block1: @Composable() -&gt; Unit): [FioriObjectCellData.Builder](index.md) |
| [setBlock2](set-block2.md) | [JVM]<br>fun [setBlock2](set-block2.md)(block2: @Composable() -&gt; Unit): [FioriObjectCellData.Builder](index.md) |
| [setCellClickable](set-cell-clickable.md) | [JVM]<br>fun [setCellClickable](set-cell-clickable.md)(cellClickable: Boolean): [FioriObjectCellData.Builder](index.md)<br>Make the Fiori Object Cell clickable. |
| [setCellSwipeable](set-cell-swipeable.md) | [JVM]<br>fun [setCellSwipeable](set-cell-swipeable.md)(cellSwipeable: Boolean): [FioriObjectCellData.Builder](index.md)<br>Make the Fiori Object Cell swipeable or not. |
| [setContentDescription](set-content-description.md) | [JVM]<br>fun [setContentDescription](set-content-description.md)(contentDescription: String): [FioriObjectCellData.Builder](index.md)<br>Set the ContentDescription for accessibility. |
| [setDescription](set-description.md) | [JVM]<br>fun [setDescription](set-description.md)(description: String?): [FioriObjectCellData.Builder](index.md)<br>Set the Description to Fiori Object Cell. User can define the display line number by `FioriObjectCellDefaults.styles(descriptionDisplayLineMaxNumber)`. |
| [setDisplayProcess](set-display-process.md) | [JVM]<br>fun [setDisplayProcess](set-display-process.md)(displayProcess: MutableState&lt;Boolean&gt;): [FioriObjectCellData.Builder](index.md)<br>Set the Fiori Object Cell to display a process. |
| [setDisplayReadIndicator](set-display-read-indicator.md) | [JVM]<br>fun [setDisplayReadIndicator](set-display-read-indicator.md)(displayReadIndicator: MutableState&lt;Boolean&gt;): [FioriObjectCellData.Builder](index.md)<br>Set the Fiori Object Cell to display a ReadIndicator at the start of the Cell. |
| [setDisplaySelectBox](set-display-select-box.md) | [JVM]<br>fun [setDisplaySelectBox](set-display-select-box.md)(displaySelectBox: MutableState&lt;Boolean&gt;): [FioriObjectCellData.Builder](index.md)<br>Set the Fiori Object Cell to display a select box at the start of the cell. |
| [setEnable](set-enable.md) | [JVM]<br>fun [setEnable](set-enable.md)(enabled: Boolean): [FioriObjectCellData.Builder](index.md)<br>Set the Fiori Object Cell as enabled or disabled. The background color will change based on the state. |
| [setFootnote](set-footnote.md) | [JVM]<br>fun [setFootnote](set-footnote.md)(footnote: String?): [FioriObjectCellData.Builder](index.md)<br>Set the Footnote to Fiori Object Cell. User can define the display line number by `FioriObjectCellDefaults.styles(footnoteDisplayLineMaxNumber)`. |
| [setHeadline](set-headline.md) | [JVM]<br>fun [setHeadline](set-headline.md)(headline: String): [FioriObjectCellData.Builder](index.md)<br>Set the String type headline to Fiori Object Cell |
| [setIconStack](set-icon-stack.md) | [JVM]<br>fun [setIconStack](set-icon-stack.md)(iconStack: List&lt;[IconStackElement](../../-icon-stack-element/index.md)&gt;?): [FioriObjectCellData.Builder](index.md)<br>Set the IconStack to Fiori Object Cell, IconStack can display either text or a icon, usually two is maximum number, User can modify the max number in FioriObjectCellDefaults.styles(iconStackDisplayNumber) |
| [setIsSelected](set-is-selected.md) | [JVM]<br>fun [setIsSelected](set-is-selected.md)(isSelected: MutableState&lt;Boolean&gt;): [FioriObjectCellData.Builder](index.md)<br>The select box will be checked if `isSelected` is set to true. |
| [setKPI](set-k-p-i.md) | [JVM]<br>fun [setKPI](set-k-p-i.md)(kpi: [FioriNumericKpiData](../../../com.sap.cloud.mobile.fiori.compose.kpi.model/-fiori-numeric-kpi-data/index.md)?): [FioriObjectCellData.Builder](index.md)<br>Set the KPI data to Fiori Object Cell. |
| [setLabelButton](set-label-button.md) | [JVM]<br>fun [setLabelButton](set-label-button.md)(labelButton: [LabelButton](../../-label-button/index.md)): [FioriObjectCellData.Builder](index.md)<br>Set the Action to Fiori Object Cell,this Action on the right end of Fiori Object Cell |
| [setOverflowAction](set-overflow-action.md) | [JVM]<br>fun [setOverflowAction](set-overflow-action.md)(menuItems: List&lt;[FioriMenuItem](../../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md)&gt;?, action: ([FioriMenuItem](../../../com.sap.cloud.mobile.fiori.compose.dropdownmenu/-fiori-menu-item/index.md), Int?) -&gt; Unit): [FioriObjectCellData.Builder](index.md)<br>Set the overflow actions for the cell. |
| [setRating](set-rating.md) | [JVM]<br>fun [setRating](set-rating.md)(ratingElement: [RatingElement](../../-rating-element/index.md)?): [FioriObjectCellData.Builder](index.md)<br>Set the rating element for the cell. |
| [setRightAccessory](set-right-accessory.md) | [JVM]<br>fun [setRightAccessory](set-right-accessory.md)(rightAccessory: @Composable() -&gt; Unit): [FioriObjectCellData.Builder](index.md)<br>Set the callback for when an overflow action is clicked. |
| [setStatus](set-status.md) | [JVM]<br>fun [~~setStatus~~](set-status.md)(status: [FioriObjectCellStatusData](../../-fiori-object-cell-status-data/index.md)?): [FioriObjectCellData.Builder](index.md)<br>Set the status to Fiori Object Cell. Status can contain an icon and text. |
| [setStatusInfoLabel](set-status-info-label.md) | [JVM]<br>fun [setStatusInfoLabel](set-status-info-label.md)(statusInfoLabel: [FioriStatusInfoLabelDataInOC](../../-fiori-status-info-label-data-in-o-c/index.md)?): [FioriObjectCellData.Builder](index.md)<br>Set the status info label for the cell. |
| [setSubheadline](set-subheadline.md) | [JVM]<br>fun [setSubheadline](set-subheadline.md)(subheadline: String?): [FioriObjectCellData.Builder](index.md)<br>Set the String type Subheadline to Fiori Object Cell. User can define the display line number by `FioriObjectCellDefaults.styles(subheadlineDisplayLineMaxNumber)`. |
| [setSubStatus](set-sub-status.md) | [JVM]<br>fun [~~setSubStatus~~](set-sub-status.md)(subStatus: [FioriObjectCellStatusData](../../-fiori-object-cell-status-data/index.md)?): [FioriObjectCellData.Builder](index.md)<br>Set the subStatus to Fiori Object Cell. Substatus displays under the status. |
| [setSubStatusInfoLabel](set-sub-status-info-label.md) | [JVM]<br>fun [setSubStatusInfoLabel](set-sub-status-info-label.md)(subStatusInfoLabel: [FioriStatusInfoLabelDataInOC](../../-fiori-status-info-label-data-in-o-c/index.md)?): [FioriObjectCellData.Builder](index.md)<br>Set the substatus info label for the cell. |
| [setTags](set-tags.md) | [JVM]<br>fun [setTags](set-tags.md)(tags: List&lt;[FioriTagData](../../../com.sap.cloud.mobile.fiori.compose.tag.model/-fiori-tag-data/index.md)&gt;): [FioriObjectCellData.Builder](index.md)<br>Set the Tags to Fiori Object Cell. |
