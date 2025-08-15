//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentDefaults](index.md)/[textStyles](text-styles.md)

# textStyles

[JVM]\

@Composable

fun [textStyles](text-styles.md)(gridItemPrimaryLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.sapFioriTextAppearanceCaption2.copy(
            fontWeight = FontWeight.ExtraBold,
            color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1
        ), gridItemSecondaryLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.sapFioriTextAppearanceCaption1.copy(
            color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2
        ), gridItemTertiaryLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.sapFioriTextAppearanceCaption1.copy(
            color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT3
        ), bottomSheetHeaderTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody2, bottomSheetActionTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1, menuItemActionTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1, listItemObjectCellTextStyles: [FioriObjectCellTextStyles](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-text-styles/index.md) = FioriObjectCellDefaults.textStyles(
            headlineTextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2.copy(
                color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1
            ),
            subheadlineTextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1.copy(
                color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1
            ),
            statusTextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody2.copy(
                color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2
            )
        ), headerTextStyles: [FioriHeaderTypography](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-header-typography/index.md) = FioriHeaderDefaults.headerTypographyRegular(
            headerTypography = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2.copy(
                fontWeight = FontWeight.SemiBold
            )
        ), helperTextStyle: TextStyle = FioriTextStyleCaption1): [FioriAttachmentTextStyles](../-fiori-attachment-text-styles/index.md)

Creates a [FioriAttachmentTextStyles](../-fiori-attachment-text-styles/index.md) that represents the different text style used in parts of the [FioriAttachment](../-fiori-attachment.md) in different states.

#### Parameters

JVM

| | |
|---|---|
| gridItemPrimaryLabelTextStyle | text style of attachment item label in view mode with grid layout |
| gridItemSecondaryLabelTextStyle | text style of secondary information for attachment item in grid layout |
| gridItemTertiaryLabelTextStyle | text style of tertiary information for attachment item in grid layout |
| bottomSheetHeaderTextStyle | text style of the bottom sheet header |
| bottomSheetActionTextStyle | text style of action label in the bottom sheet |
| menuItemActionTextStyle | text style of action label in the drop down menu |
| listItemObjectCellTextStyles | text style used for attachment item row which was presented with [FioriObjectCell](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell.md). |
| headerTextStyles | text style used for attachment header |
| helperTextStyle | text style used for attachment helperText |

[JVM]\

@Composable

fun [~~textStyles~~](text-styles.md)(headerTextLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody2, headerButtonTextStyle: [FioriButtonFont](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-font/index.md) = FioriTextButtonDefault.font(), attachmentItemEditLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1, attachmentItemListLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1, attachmentItemGridLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1.copy(
            fontSize = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1.fontSize.times(
                0.7
            )
        ), gridItemPrimaryLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.sapFioriTextAppearanceCaption2.copy(
            fontWeight = FontWeight.ExtraBold,
            color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1
        ), gridItemSecondaryLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.sapFioriTextAppearanceCaption1.copy(
            color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2
        ), gridItemTertiaryLabelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.sapFioriTextAppearanceCaption1.copy(
            color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT3
        ), bottomSheetHeaderTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody2, bottomSheetActionTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1, menuItemActionTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1, listItemObjectCellTextStyles: [FioriObjectCellTextStyles](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-text-styles/index.md) = FioriObjectCellDefaults.textStyles(
            headlineTextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2.copy(
                color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1
            ),
            subheadlineTextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1.copy(
                color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1
            ),
            statusTextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody2.copy(
                color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2
            )
        ), headerTextStyles: [FioriHeaderTypography](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-header-typography/index.md) = FioriHeaderDefaults.headerTypography(isInCard = false), helperTextStyle: TextStyle = FioriTextStyleCaption1): [FioriAttachmentTextStyles](../-fiori-attachment-text-styles/index.md)

---

### Deprecated

It appears that some parameters have been deprecated. Please use the new ones with the same name but with different parameters.

#### Replace with

```kotlin
textStyles(gridItemPrimaryLabelTextStyle = gridItemPrimaryLabelTextStyle,
        gridItemSecondaryLabelTextStyle = gridItemSecondaryLabelTextStyle,
        gridItemTertiaryLabelTextStyle = gridItemTertiaryLabelTextStyle,
        bottomSheetHeaderTextStyle = bottomSheetHeaderTextStyle,
        bottomSheetActionTextStyle = bottomSheetActionTextStyle,
        menuItemActionTextStyle = menuItemActionTextStyle,
        listItemObjectCellTextStyles = listItemObjectCellTextStyles,
        headerTextStyles = headerTextStyles)
```
---

Creates a [FioriAttachmentTextStyles](../-fiori-attachment-text-styles/index.md) that represents the different text style used in parts of the [FioriAttachment](../-fiori-attachment.md) in different states.

#### Parameters

JVM

| | |
|---|---|
| headerTextLabelTextStyle | (Deprecated and replaced with headerTextStyles) text style of attachment header label |
| headerButtonTextStyle | (Deprecated and don't supported anymore) text style of the add button on attachment header |
| attachmentItemEditLabelTextStyle | (Deprecated and replaced with listItemObjectCellTextStyles.headlineTextStyle) text style of attachment item label in edit mode |
| attachmentItemListLabelTextStyle | (Deprecated and replaced with listItemObjectCellTextStyles.headlineTextStyle) text style of attachment item label in view mode with list layout |
| attachmentItemGridLabelTextStyle | (Deprecated and replaced with gridItemPrimaryLabelTextStyle) text style of attachment item label in view mode with grid layout |
| gridItemPrimaryLabelTextStyle | text style of attachment item label in view mode with grid layout |
| gridItemSecondaryLabelTextStyle | text style of secondary information for attachment item in grid layout |
| gridItemTertiaryLabelTextStyle | text style of tertiary information for attachment item in grid layout |
| bottomSheetHeaderTextStyle | text style of the bottom sheet header |
| bottomSheetActionTextStyle | text style of action label in the bottom sheet |
| menuItemActionTextStyle | text style of action label in the drop down menu |
| listItemObjectCellTextStyles | text style used for attachment item row which was presented with [FioriObjectCell](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell.md). |
| headerTextStyles | text style used for attachment header |
| helperTextStyle | text style used for attachment helperText |
