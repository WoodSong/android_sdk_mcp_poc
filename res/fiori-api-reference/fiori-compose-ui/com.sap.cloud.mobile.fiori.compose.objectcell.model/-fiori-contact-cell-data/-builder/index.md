//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../../index.md)/[FioriContactCellData](../index.md)/[Builder](index.md)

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
| [build](build.md) | [JVM]<br>fun [build](build.md)(): [FioriContactCellData](../index.md) |
| [setAnnotatedFootnote](set-annotated-footnote.md) | [JVM]<br>fun [setAnnotatedFootnote](set-annotated-footnote.md)(annotatedFootnote: MutableState&lt;AnnotatedString&gt;?): [FioriContactCellData.Builder](index.md)<br>Set the AnnotatedString type Footnote to Fiori Contact Cell,user can define the display line number by FioriObjectCellDefaults.styles(footnoteDisplayLineMaxNumber) |
| [setAnnotatedHeadline](set-annotated-headline.md) | [JVM]<br>fun [setAnnotatedHeadline](set-annotated-headline.md)(annotatedHeadline: MutableState&lt;AnnotatedString&gt;?): [FioriContactCellData.Builder](index.md)<br>Set the AnnotatedString type headline to Fiori Contact Cell, Please don't set both headline and annotatedHeadline |
| [setAnnotatedSubheadline](set-annotated-subheadline.md) | [JVM]<br>fun [setAnnotatedSubheadline](set-annotated-subheadline.md)(annotatedSubheadline: MutableState&lt;AnnotatedString&gt;?): [FioriContactCellData.Builder](index.md) |
| [setAvatar](set-avatar.md) | [JVM]<br>fun [setAvatar](set-avatar.md)(avatar: [FioriAvatarConstruct](../../../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)?): [FioriContactCellData.Builder](index.md)<br>Set the Avatar to Fiori Contact Cell,This Avatar displays next to headline |
| [setCellClickable](set-cell-clickable.md) | [JVM]<br>fun [setCellClickable](set-cell-clickable.md)(cellClickable: Boolean): [FioriContactCellData.Builder](index.md)<br>Make the Fiori Contact Cell clickable |
| [setCellSwipeable](set-cell-swipeable.md) | [JVM]<br>fun [setCellSwipeable](set-cell-swipeable.md)(cellSwipeable: Boolean): [FioriContactCellData.Builder](index.md)<br>Make the Fiori Contact Cell be able to swipe or not |
| [setContactActions](set-contact-actions.md) | [JVM]<br>fun [setContactActions](set-contact-actions.md)(contactActions: List&lt;[Action](../../-action/index.md)&gt;?): [FioriContactCellData.Builder](index.md) |
| [setContentDescription](set-content-description.md) | [JVM]<br>fun [setContentDescription](set-content-description.md)(contentDescription: String): [FioriContactCellData.Builder](index.md)<br>Set the ContentDescription for ACC. |
| [setDisplaySelectBox](set-display-select-box.md) | [JVM]<br>fun [setDisplaySelectBox](set-display-select-box.md)(displaySelectBox: MutableState&lt;Boolean&gt;): [FioriContactCellData.Builder](index.md)<br>Set the Fiori Contact Cell to display a select box in the start of Fiori Contact Cell. |
| [setEnable](set-enable.md) | [JVM]<br>fun [setEnable](set-enable.md)(enabled: Boolean): [FioriContactCellData.Builder](index.md)<br>Set the Fiori Contact Cell as enable or disable. The background color will change base on it |
| [setFocusable](set-focusable.md) | [JVM]<br>fun [setFocusable](set-focusable.md)(focusable: Boolean): [FioriContactCellData.Builder](index.md) |
| [setFootnote](set-footnote.md) | [JVM]<br>fun [setFootnote](set-footnote.md)(footnote: String?): [FioriContactCellData.Builder](index.md)<br>Set the Footnote to Fiori Contact Cell,user can define the display line number by FioriObjectCellDefaults.styles(footnoteDisplayLineMaxNumber) |
| [setHeadline](set-headline.md) | [JVM]<br>fun [setHeadline](set-headline.md)(headline: String): [FioriContactCellData.Builder](index.md)<br>Set the String type headline to Fiori Contact Cell |
| [setIsSelected](set-is-selected.md) | [JVM]<br>fun [setIsSelected](set-is-selected.md)(isSelected: MutableState&lt;Boolean&gt;): [FioriContactCellData.Builder](index.md)<br>The select box will be checked if set isSelected to true |
| [setSubheadline](set-subheadline.md) | [JVM]<br>fun [setSubheadline](set-subheadline.md)(subheadline: String?): [FioriContactCellData.Builder](index.md)<br>Set the String type Subheadline to Fiori Contact Cell,user can define the display line number by FioriObjectCellDefaults.styles(subheadlineDisplayLineMaxNumber) |
