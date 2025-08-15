//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentDefaults](index.md)/[colors](colors.md)

# colors

[JVM]\

@Composable

fun [colors](colors.md)(bottomSheetActionLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, menuItemActionLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, actionMenuDividerColor: Color = Color.LightGray, actionBottomSheetDividerColor: Color = Color.LightGray, attachmentItemThumbnailTintColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, listItemThumbnailBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorAccentBackground9, gridItemThumbnailBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorAccentBackground9, gridItemContentIndicationColor: Color = if (isSystemInDarkTheme()) Color.Black else Color.White, listItemObjectCellColors: [FioriObjectCellColors](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-colors/index.md) = FioriObjectCellDefaults.colors(
            headlineColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1,
            subheadlineColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1,
            statusNeutralColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2,
            iconButtonFocusBorderColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
        ), headerColors: [FioriHeaderColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-header-colors/index.md) = if (isSystemInDarkTheme()) FioriHeaderDefaults.colorsDark(
            textButtonColor = FioriTextButtonDefault.color(
                focusedBorderColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
            ),
            iconButtonColors = FioriStandardIconButtonDefaults.colors(
                contentColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4,
                focusBorderColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
            )
        )
        else FioriHeaderDefaults.colorsLight(
            textButtonColor = FioriTextButtonDefault.color(
                focusedBorderColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
            ),
            iconButtonColors = FioriStandardIconButtonDefaults.colors(
                contentColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4,
                focusBorderColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
            )
        ), placeholderColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT3, helperTextColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT3, errorMessageColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorHeaderSemanticNegative): [FioriAttachmentColors](../-fiori-attachment-colors/index.md)

Creates a [FioriAttachmentColors](../-fiori-attachment-colors/index.md) that represents the different colors used in parts of the [FioriAttachment](../-fiori-attachment.md) in different states.

#### Parameters

JVM

| | |
|---|---|
| bottomSheetActionLabelColor | the color of the action label presented in bottom sheet on mobile |
| menuItemActionLabelColor | the color of the action label presented in drop down menu on tablet |
| actionMenuDividerColor | the color of the divider in drop down menu |
| actionBottomSheetDividerColor | the color of the divider in bottom sheet |
| attachmentItemThumbnailTintColor | the color used for attachment item thumbnail image |
| listItemThumbnailBackgroundColor | the background color for the attachment item thumbnail in list mode |
| gridItemThumbnailBackgroundColor | the background color for the attachment item thumbnail in grid mode |
| gridItemContentIndicationColor | the indication color for clickable attachment item |
| listItemObjectCellColors | colors used for list attachment item row which was presented with [FioriObjectCell](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell.md) |
| headerColors | colors used for attachment header which was presented with [FioriHeader](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-header.md) |
| placeholderColor | the color used for attachment placeholder text |
| helperTextColor | the color used for attachment helper text |
| errorMessageColor | the color used for displaying the error message when the attachment is in an error state. |

[JVM]\

@Composable

fun [~~colors~~](colors.md)(headerButtonColor: [FioriTextButtonColor](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-color/index.md) = FioriTextButtonDefault.color(
            textColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorS2,
            focusedTextColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorS2
        ), deleteIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4, switcherIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4, bottomSheetActionLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, menuItemActionLabelColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, actionMenuDividerColor: Color = Color.LightGray, actionBottomSheetDividerColor: Color = Color.LightGray, attachmentItemGridLabelColor: Color = Color.White, attachmentItemGridLabelBlockColor: Color = if (!isSystemInDarkTheme()) Color.Black.copy(
            alpha = 0.4f
        ) else Color.LightGray.copy(alpha = 0.4f), attachmentItemListLabelColor: Color = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1.color, attachmentItemThumbnailTintColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, listItemThumbnailBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorAccentBackground9, gridItemThumbnailBackgroundColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorAccentBackground9, gridItemContentIndicationColor: Color = if (isSystemInDarkTheme()) Color.Black else Color.White, listItemObjectCellColors: [FioriObjectCellColors](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-colors/index.md) = FioriObjectCellDefaults.colors(
            headlineColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1,
            subheadlineColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1,
            statusNeutralColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2,
            iconButtonFocusBorderColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
        ), headerColors: [FioriHeaderColors](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-header-colors/index.md) = if (isSystemInDarkTheme()) FioriHeaderDefaults.colorsDark(
            textButtonColor = FioriTextButtonDefault.color(
                focusedBorderColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
            ),
            iconButtonColors = FioriStandardIconButtonDefaults.colors(
                contentColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4,
                focusBorderColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
            )
        )
        else FioriHeaderDefaults.colorsLight(
            textButtonColor = FioriTextButtonDefault.color(
                focusedBorderColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
            ),
            iconButtonColors = FioriStandardIconButtonDefaults.colors(
                contentColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4,
                focusBorderColor = MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
            )
        ), placeholderColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT3, helperTextColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT3, errorMessageColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorHeaderSemanticNegative): [FioriAttachmentColors](../-fiori-attachment-colors/index.md)

---

### Deprecated

It appears that some parameters have been deprecated. Please use the new ones with the same name but with different parameters.

#### Replace with

```kotlin
colors(bottomSheetActionLabelColor = bottomSheetActionLabelColor,
        menuItemActionLabelColor = menuItemActionLabelColor,
        actionMenuDividerColor = actionMenuDividerColor,
        actionBottomSheetDividerColor = actionBottomSheetDividerColor,
        attachmentItemThumbnailTintColor = attachmentItemThumbnailTintColor,
        listItemThumbnailBackgroundColor = listItemThumbnailBackgroundColor,
        gridItemThumbnailBackgroundColor = gridItemThumbnailBackgroundColor,
        gridItemContentIndicationColor = gridItemContentIndicationColor,
        listItemObjectCellColors = listItemObjectCellColors,
        headerColors = headerColors)
```
---

Creates a [FioriAttachmentColors](../-fiori-attachment-colors/index.md) that represents the different colors used in parts of the [FioriAttachment](../-fiori-attachment.md) in different states.

#### Parameters

JVM

| | |
|---|---|
| headerButtonColor | (Deprecated and replaced with headerColors.textButtonColor) the color of the add button on the attachment header |
| deleteIconColor | (Deprecated and replaced with listItemObjectCellColors.iconButtonColor) the color of the delete icon for each attachment item |
| switcherIconColor | (Deprecated and replaced with headerColors.iconButtonColors) the color of the switcher icon button which allow to switch between list and grid layout for attachment items |
| bottomSheetActionLabelColor | the color of the action label presented in bottom sheet on mobile |
| menuItemActionLabelColor | the color of the action label presented in drop down menu on tablet |
| actionMenuDividerColor | the color of the divider in drop down menu |
| actionBottomSheetDividerColor | the color of the divider in bottom sheet |
| attachmentItemGridLabelColor | (Deprecated and the color can be set via listItemObjectCellTextStyles.headlineTextStyle)the attachment item label color in grid layout |
| attachmentItemGridLabelBlockColor | (Deprecated and don't supported anymore)the attachment item label block background color in grid layout |
| attachmentItemListLabelColor | (Deprecated and the color can be set via listItemObjectCellTextStyles.headlineTextStyle) the attachment item label color in list layout |
| attachmentItemThumbnailTintColor | the color used for attachment item thumbnail image |
| listItemThumbnailBackgroundColor | the background color for the attachment item thumbnail in list mode |
| gridItemThumbnailBackgroundColor | the background color for the attachment item thumbnail in grid mode |
| gridItemContentIndicationColor | the indication color for clickable attachment item |
| listItemObjectCellColors | colors used for list attachment item row which was presented with [FioriObjectCell](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell.md) |
| headerColors | colors used for attachment header which was presented with [FioriHeader](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-header.md) |
| placeholderColor | the color used for attachment placeholder text |
| helperTextColor | the color used for attachment helper text |
| errorMessageColor | when error,the color used for attachment helper text |
