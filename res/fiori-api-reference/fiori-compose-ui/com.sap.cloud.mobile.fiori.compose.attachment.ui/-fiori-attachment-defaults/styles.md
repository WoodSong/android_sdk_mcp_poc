//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentDefaults](index.md)/[styles](styles.md)

# styles

[JVM]\

@Composable

fun [styles](styles.md)(containerPaddingValues: PaddingValues = PaddingValues(0.dp), attachmentItemRowPaddingValues: PaddingValues = PaddingValues(
            horizontal = getHorizontalPaddingBasedOnWindowWidthSize()
        ), actionMenuOffset: DpOffset = DpOffset(
                x = LocalConfiguration.current.screenWidthDp.dp.div(if (LocalConfiguration.current.orientation == Configuration.ORIENTATION_LANDSCAPE) 2 else 3),
                y = LocalConfiguration.current.screenWidthDp.dp.div(20)
            ), gridContainerPaddingValues: PaddingValues = PaddingValues(
            start = getHorizontalPaddingBasedOnWindowWidthSize(),
            end = getHorizontalPaddingBasedOnWindowWidthSize(),
            top = 11.dp
        ), attachmentItemsGridColumn: Int = 0, actionMenuItemHeight: Dp = 48.dp, actionMenuItemPaddingValues: PaddingValues = PaddingValues(
            horizontal = 16.dp
        ), actionMenuItemLabelPaddingValues: PaddingValues = PaddingValues(
            horizontal = 24.dp
        ), actionMenuDividerItemHeight: Dp = 16.dp, actionMenuDividerThickness: Dp = 1.dp, actionMenuItemIconSize: DpSize = DpSize(24.dp, 24.dp), actionBottomSheetItemIconSize: DpSize = DpSize(24.dp, 24.dp), actionBottomSheetContainerPaddingValues: PaddingValues = PaddingValues(0.dp), actionBottomSheetHeaderRowHeight: Dp = 48.dp, actionBottomSheetHeaderRowPaddingValues: PaddingValues = PaddingValues(
            top = 8.dp,
            start = 16.dp,
            end = 16.dp
        ), actionBottomSheetDividerItemHeight: Dp = 16.dp, actionBottomSheetDividerThickness: Dp = 1.dp, actionBottomSheetItemHeight: Dp = 48.dp, actionBottomSheetItemPaddingValues: PaddingValues = PaddingValues(
            start = 16.dp,
            end = 16.dp
        ), actionBottomSheetItemLabelPaddingValues: PaddingValues = PaddingValues(
            start = 32.dp
        ), listItemThumbnailImageSize: DpSize = DpSize(24.dp, 24.dp), gridItemsSpaces: Pair&lt;Dp, Dp&gt; = Pair(
            16.dp,
            16.dp
        ), gridItemInnerPaddings: PaddingValues = PaddingValues(6.dp), focusedGridItemShape: Shape = RoundedCornerShape(22.dp), gridItemBorder: BorderStroke = BorderStroke(
            0.dp,
            Color.Transparent
        ), focusedGridItemBorder: BorderStroke = BorderStroke(
            2.dp,
            MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
        ), gridItemThumbnailBorder: BorderStroke = BorderStroke(
            1.dp,
            MaterialTheme.fioriHorizonAttributes.SapFioriColorSectionDivider
        ), gridItemFocusedThumbnailBorder: BorderStroke = gridItemThumbnailBorder, gridItemThumbnailBorderShape: Shape = RoundedCornerShape(16.dp), gridItemFocusedThumbnailBorderShape: Shape = gridItemThumbnailBorderShape, gridItemMaxWidth: Dp = if (isWindowSizeMediumOrExpanded()) 200.dp else 116.dp, gridItemThumbnailImageSize: DpSize = DpSize(40.dp, 40.dp), gridItemThumbnailLabelSpace: Dp = 4.dp, maxAttachmentsNumber: Int = Int.MAX_VALUE, bottomSheetBottomPadding: Dp = 16.dp, listItemObjectCellStyles: [FioriObjectCellStyles](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-styles/index.md) = FioriObjectCellDefaults.styles(
            headlineDisplayLineMaxNumber = 2,
            subheadlineDisplayLineMaxNumber = 1,
            objectCellEndPadding = attachmentItemRowPaddingValues.calculateEndPadding(
                LayoutDirection.Ltr
            )
        ), headerHeight: Dp = 48.dp, headerStyles: [FioriHeaderStyles](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-header-styles/index.md) = FioriHeaderDefaults.styles(
            textButtonHeaderContainerPaddings = PaddingValues(
                start = FioriHeaderDefaults.styles()
                    .headerContainerPaddings(isIconButtonHeader = false).value.calculateStartPadding(
                        LayoutDirection.Ltr
                    ),
                end = FioriHeaderDefaults.styles()
                    .headerContainerPaddings(isIconButtonHeader = false).value.calculateEndPadding(
                        LayoutDirection.Ltr
                    ),
                top = 0.dp,
                bottom = 0.dp
            ),
            iconButtonHeaderContainerPaddings = PaddingValues(
                start = FioriHeaderDefaults.styles()
                    .headerContainerPaddings(isIconButtonHeader = true).value.calculateStartPadding(
                        LayoutDirection.Ltr
                    ),
                end = 8.dp,
                top = 0.dp,
                bottom = 0.dp
            ),
            iconButtonStyles = FioriStandardIconButtonDefaults.styles(
                outerVerticalPadding = 0.dp,
                outerHorizontalPadding = 0.dp
            )
        ), enableAddButton: Boolean = true, visibleHandelButtonPaddingValues: PaddingValues = PaddingValues(
            horizontal = getHorizontalPaddingBasedOnWindowWidthSize(),
            vertical = 6.dp
        ), deleteActionIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(
            resId = R.drawable.ic_close_black_24dp,
            contentDescription = stringResource(id = R.string.attachment_remove_icon_desc)
        ), gridItemSecondaryInfoMaxLines: Int = 1, gridItemTertiaryInfoMaxLines: Int = 1, maxHeightInScrollMode: Dp = Dp.Unspecified, useNavigationBarPadding: Boolean = false): [FioriAttachmentStyles](../-fiori-attachment-styles/index.md)

Creates a [FioriAttachmentStyles](../-fiori-attachment-styles/index.md) that represents the different padding, height and weight used in parts of the [FioriAttachment](../-fiori-attachment.md).

#### Parameters

JVM

| | |
|---|---|
| containerPaddingValues | padding of the container |
| attachmentItemRowPaddingValues | the padding of attachment item row |
| actionMenuOffset | offset of position for the drop down action menu on tablet. SeeDropdownMenu |
| gridContainerPaddingValues | the content padding of the grid layout |
| attachmentItemsGridColumn | the column in attachment items grid layout. By default, it was 0 and the presented column was calculated according to the screen's width(2 columns for less than 412.dp and at least 3 columns for width more than 412.dp) |
| gridItemsSpaces | a pair of Dp was used as the grid layout arrangement. The first value was for horizontal arrangement and second was for vertical arrangement |
| gridItemInnerPaddings | the inner paddings for gird item. |
| focusedGridItemShape | the shape of the attachment item which was focused in grid layout |
| gridItemBorder | the attachment item border in grid layout |
| gridItemMaxWidth | the max width of the attachment item in grid layout |
| gridItemThumbnailImageSize | the icon size of the attachment item thumbnail. |
| gridItemThumbnailLabelSpace | the space between the item's thumbnail and item's label in grid mode. |
| focusedGridItemBorder | the attachment item border in grid layout when it was focused |
| actionMenuItemHeight | the height of the action item row in drop down menu |
| actionMenuItemPaddingValues | padding of the action item row in drop down menu |
| actionMenuItemLabelPaddingValues | padding of the action label in drop down menu |
| actionMenuDividerItemHeight | the height of the action item row in drop down menu |
| actionMenuDividerThickness | thickness of the divider in drop down menu |
| actionMenuItemIconSize | the action icon size in drop down menu |
| actionBottomSheetItemIconSize | the action icon size in bottom sheet |
| actionBottomSheetContainerPaddingValues | container padding of actions in bottom sheet |
| actionBottomSheetHeaderRowHeight | height of the header row in bottom sheet |
| actionBottomSheetHeaderRowPaddingValues | padding of the header row in bottom sheet |
| actionBottomSheetDividerItemHeight | height of the divider in bottom sheet |
| actionBottomSheetDividerThickness | thickness of the divider in bottom sheet |
| actionBottomSheetItemHeight | height of the action item row in bottom sheet |
| actionBottomSheetItemPaddingValues | padding of the action item row in bottom sheet |
| actionBottomSheetItemLabelPaddingValues | padding of the action label in bottom sheet |
| maxAttachmentsNumber | the allowed maximum number of attachments |
| bottomSheetBottomPadding | the bottom padding of the bottom sheet for action menu |
| listItemObjectCellStyles | styles used for attachment item row which was presented with [FioriObjectCell](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell.md) |
| headerHeight | height of the attachment header. See [FioriHeader](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-header.md) |
| headerStyles | styles used for attachment header. See [FioriHeader](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-header.md) |
| enableAddButton | indicates whether to enable the add button on the attachment header. Please note, this setting will only take effect if the maximum number of attachments, defined by 'maxAttachmentsNumber', has not been reached. If the maximum limit has been reached, the 'Add' button will be disabled. |
| visibleHandelButtonPaddingValues | the padding of the visible handle button |
| deleteActionIcon | the delete action icon. See [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md). |
| gridItemSecondaryInfoMaxLines | the max lines of the secondary information for attachment item in grid layout |
| gridItemTertiaryInfoMaxLines | the max lines of the tertiary information for attachment item in grid layout |
| maxHeightInScrollMode | the max height used when 'verticalScrollable' is true for [FioriAttachment](../-fiori-attachment.md). It will used to control the max height for scrollable layout use internally to make sure the helper text or error message displayed well. |
| useNavigationBarPadding | indicates whether to apply the navigation bar padding to ModalBottomSheet. It was for Joule Panel display attachments. |

[JVM]\

@Composable

fun [~~styles~~](styles.md)(containerPaddingValues: PaddingValues = PaddingValues(0.dp), headerRowHeight: Dp = 48.dp, headerRowPaddingValues: PaddingValues = PaddingValues(
            horizontal = getHorizontalPaddingBasedOnWindowWidthSize()
        ), headerButtonStyles: [FioriTextButtonStyles](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-styles/index.md) = FioriTextButtonDefault.styles(
            symbolStartPadding = 0.dp,
            symbolEndPadding = 0.dp,
            labelStartPadding = 16.dp,
            labelEndPadding = 16.dp,
            innerHorizontalPadding = 0.dp
        ), attachmentItemRowHeight: Dp = 64.dp, attachmentItemRowPaddingValues: PaddingValues = PaddingValues(
            horizontal = getHorizontalPaddingBasedOnWindowWidthSize()
        ), attachmentItemRowBorder: BorderStroke = BorderStroke(
            0.dp,
            Color.Transparent
        ), focusedAttachmentItemRowBorder: BorderStroke = BorderStroke(
            2.dp,
            MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
        ), attachmentItemLabelPaddingValues: PaddingValues = PaddingValues(
            start = 16.dp
        ), attachmentItemThumbnailShape: Shape = RoundedCornerShape(4.dp), attachmentItemThumbnailSize: DpSize = DpSize(40.dp, 40.dp), attachmentItemThumbnailBorder: BorderStroke? = BorderStroke(
            0.dp,
            Color.Transparent
        ), deleteActionIconSize: DpSize = DpSize(24.dp, 24.dp), deleteActionIconTouchSize: DpSize = DpSize(48.dp, 48.dp), deleteActionIconBorder: BorderStroke = BorderStroke(
            0.dp,
            Color.Transparent
        ), focusedDeleteActionIconBorder: BorderStroke = BorderStroke(
            2.dp,
            MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
        ), switcherIconSize: DpSize = DpSize(24.dp, 24.dp), switcherIconTouchSize: DpSize = DpSize(48.dp, 48.dp), actionMenuOffset: DpOffset = DpOffset(
                x = LocalConfiguration.current.screenWidthDp.dp.div(if (LocalConfiguration.current.orientation == Configuration.ORIENTATION_LANDSCAPE) 2 else 3),
                y = LocalConfiguration.current.screenWidthDp.dp.div(20)
            ), gridContainerPaddingValues: PaddingValues = PaddingValues(
            start = getHorizontalPaddingBasedOnWindowWidthSize(),
            end = getHorizontalPaddingBasedOnWindowWidthSize(),
            top = 11.dp
        ), attachmentItemsGridColumn: Int = 0, attachmentItemGridPaddingValues: PaddingValues = PaddingValues(
            if (isWindowSizeMediumOrExpanded()) 10.dp else 8.dp
        ), attachmentItemGridHeight: Dp = if (isWindowSizeMediumOrExpanded()) 130.dp else 110.dp, attachmentItemGridShape: Shape = RoundedCornerShape(8.dp), attachmentItemGridBorder: BorderStroke = BorderStroke(
            1.dp,
            if (isSystemInDarkTheme()) Color.LightGray.copy(alpha = 0.5f)
            else Color.Black.copy(alpha = 0.3f)
        ), focusedAttachmentItemGridBorder: BorderStroke = BorderStroke(
            2.dp,
            MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
        ), actionMenuItemHeight: Dp = 48.dp, actionMenuItemPaddingValues: PaddingValues = PaddingValues(
            horizontal = 16.dp
        ), actionMenuItemLabelPaddingValues: PaddingValues = PaddingValues(
            horizontal = 24.dp
        ), actionMenuDividerItemHeight: Dp = 16.dp, actionMenuDividerThickness: Dp = 1.dp, actionMenuItemIconSize: DpSize = DpSize(24.dp, 24.dp), actionBottomSheetItemIconSize: DpSize = DpSize(24.dp, 24.dp), actionBottomSheetContainerPaddingValues: PaddingValues = PaddingValues(0.dp), actionBottomSheetHeaderRowHeight: Dp = 48.dp, actionBottomSheetHeaderRowPaddingValues: PaddingValues = PaddingValues(
            top = 8.dp,
            start = 16.dp,
            end = 16.dp
        ), actionBottomSheetDividerItemHeight: Dp = 16.dp, actionBottomSheetDividerThickness: Dp = 1.dp, actionBottomSheetItemHeight: Dp = 48.dp, actionBottomSheetItemPaddingValues: PaddingValues = PaddingValues(
            start = 16.dp,
            end = 16.dp
        ), actionBottomSheetItemLabelPaddingValues: PaddingValues = PaddingValues(
            start = 32.dp
        ), listItemThumbnailImageSize: DpSize = DpSize(24.dp, 24.dp), gridItemsSpaces: Pair&lt;Dp, Dp&gt; = Pair(
            16.dp,
            16.dp
        ), gridItemInnerPaddings: PaddingValues = PaddingValues(6.dp), focusedGridItemShape: Shape = RoundedCornerShape(22.dp), gridItemBorder: BorderStroke = BorderStroke(
            0.dp,
            Color.Transparent
        ), focusedGridItemBorder: BorderStroke = BorderStroke(
            2.dp,
            MaterialTheme.fioriHorizonAttributes.SapFioriColorT4
        ), gridItemThumbnailBorder: BorderStroke = BorderStroke(
            1.dp,
            MaterialTheme.fioriHorizonAttributes.SapFioriColorSectionDivider
        ), gridItemFocusedThumbnailBorder: BorderStroke = gridItemThumbnailBorder, gridItemThumbnailBorderShape: Shape = RoundedCornerShape(16.dp), gridItemFocusedThumbnailBorderShape: Shape = gridItemThumbnailBorderShape, gridItemMaxWidth: Dp = if (isWindowSizeMediumOrExpanded()) 200.dp else 116.dp, gridItemThumbnailImageSize: DpSize = DpSize(40.dp, 40.dp), gridItemThumbnailLabelSpace: Dp = 4.dp, maxAttachmentsNumber: Int = Int.MAX_VALUE, bottomSheetBottomPadding: Dp = 16.dp, listItemObjectCellStyles: [FioriObjectCellStyles](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-styles/index.md) = FioriObjectCellDefaults.styles(
            headlineDisplayLineMaxNumber = 2,
            subheadlineDisplayLineMaxNumber = 1,
            objectCellEndPadding = attachmentItemRowPaddingValues.calculateEndPadding(
                LayoutDirection.Ltr
            )
        ), headerHeight: Dp = 48.dp, headerStyles: [FioriHeaderStyles](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-header-styles/index.md) = FioriHeaderDefaults.styles(
            textButtonHeaderContainerPaddings = PaddingValues(
                start = FioriHeaderDefaults.styles()
                    .headerContainerPaddings(isIconButtonHeader = false).value.calculateStartPadding(
                        LayoutDirection.Ltr
                    ),
                end = FioriHeaderDefaults.styles()
                    .headerContainerPaddings(isIconButtonHeader = false).value.calculateEndPadding(
                        LayoutDirection.Ltr
                    ),
                top = 0.dp,
                bottom = 0.dp
            ),
            iconButtonHeaderContainerPaddings = PaddingValues(
                start = FioriHeaderDefaults.styles()
                    .headerContainerPaddings(isIconButtonHeader = true).value.calculateStartPadding(
                        LayoutDirection.Ltr
                    ),
                end = 8.dp,
                top = 0.dp,
                bottom = 0.dp
            ),
            iconButtonStyles = FioriStandardIconButtonDefaults.styles(
                outerVerticalPadding = 0.dp,
                outerHorizontalPadding = 0.dp
            )
        )): [FioriAttachmentStyles](../-fiori-attachment-styles/index.md)

---

### Deprecated

It appears that some parameters have been deprecated. Please use the new ones with the same name but with different parameters.

#### Replace with

```kotlin
styles(containerPaddingValues = containerPaddingValues,
        attachmentItemRowPaddingValues = attachmentItemRowPaddingValues,
        attachmentItemsGridColumn = attachmentItemsGridColumn,
        gridItemsSpaces = gridItemsSpaces,
        gridItemInnerPaddings = gridItemInnerPaddings,
        gridContainerPaddingValues = gridContainerPaddingValues,
        focusedGridItemShape = focusedGridItemShape,
        gridItemBorder = gridItemBorder,
        gridItemThumbnailBorder = gridItemThumbnailBorder,
        gridItemFocusedThumbnailBorder = gridItemFocusedThumbnailBorder,
        gridItemThumbnailBorderShape = gridItemThumbnailBorderShape,
        gridItemFocusedThumbnailBorderShape = gridItemFocusedThumbnailBorderShape,
        gridItemMaxWidth = gridItemMaxWidth,
        gridItemSecondaryInfoMaxLines = gridItemSecondaryInfoMaxLines,
        gridItemTertiaryInfoMaxLines = gridItemTertiaryInfoMaxLines,
        listItemThumbnailImageSize = listItemThumbnailImageSize,
        gridItemThumbnailImageSize = gridItemThumbnailImageSize,
        gridItemThumbnailLabelSpace = gridItemThumbnailLabelSpace,
        focusedAttachmentItemGridBorder = focusedGridItemBorder,
        actionMenuOffset = actionMenuOffset,
        actionMenuItemHeight = actionMenuItemHeight,
        actionMenuItemPaddingValues = actionMenuItemPaddingValues,
        actionMenuItemLabelPaddingValues = actionMenuItemLabelPaddingValues,
        actionMenuDividerItemHeight = actionMenuDividerItemHeight,
        actionMenuDividerThickness = actionMenuDividerThickness,
        actionMenuItemIconSize = actionMenuItemIconSize,
        actionBottomSheetItemIconSize = actionBottomSheetItemIconSize,
        actionBottomSheetContainerPaddingValues = actionBottomSheetContainerPaddingValues,
        actionBottomSheetHeaderRowHeight = actionBottomSheetHeaderRowHeight,
        actionBottomSheetHeaderRowPaddingValues = actionBottomSheetHeaderRowPaddingValues,
        actionBottomSheetDividerItemHeight = actionBottomSheetDividerItemHeight,
        actionBottomSheetDividerThickness = actionBottomSheetDividerThickness,
        actionBottomSheetItemHeight = actionBottomSheetItemHeight,
        actionBottomSheetItemPaddingValues = actionBottomSheetItemPaddingValues,
        actionBottomSheetItemLabelPaddingValues = actionBottomSheetItemLabelPaddingValues,
        maxAttachmentsNumber = maxAttachmentsNumber,
        bottomSheetBottomPadding = bottomSheetBottomPadding,
        enableAddButton = enableAddButton,
        listItemObjectCellStyles = listItemObjectCellStyles,
        headerHeight = headerHeight,
        headerStyles = headerStyles,
        deleteActionIcon = deleteActionIcon,
        visibleHandelButtonPaddingValues = visibleHandelButtonPaddingValues)
```
---

Creates a [FioriAttachmentStyles](../-fiori-attachment-styles/index.md) that represents the different padding, height and weight used in parts of the [FioriAttachment](../-fiori-attachment.md).

#### Parameters

JVM

| | |
|---|---|
| containerPaddingValues | padding of the container |
| headerRowHeight | (Deprecated and don't supported anymore) height of attachment header |
| headerRowPaddingValues | (Deprecated and don't supported anymore) padding of attachment header |
| headerButtonStyles | (Deprecated and don't supported anymore) the [FioriTextButtonStyles](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-styles/index.md) for the add button on attachment header |
| attachmentItemRowHeight | (Deprecated and don't supported anymore) the height of attachment item row |
| attachmentItemRowPaddingValues | the padding of attachment item row |
| attachmentItemRowBorder | (Deprecated and don't supported anymore) the border of the attachment item row |
| focusedAttachmentItemRowBorder | (Deprecated) the border of the attachment item row when the row was focused |
| attachmentItemLabelPaddingValues | (Deprecated and don't supported anymore) the padding of the attachment item label |
| attachmentItemThumbnailShape | (Deprecated) the shape of the attachment item thumbnail |
| attachmentItemThumbnailSize | (Deprecated) the size of the attachment item thumbnail |
| attachmentItemThumbnailBorder | (Deprecated) the border of the attachment item thumbnail |
| deleteActionIconSize | (Deprecated) the size of the delete action icon |
| deleteActionIconTouchSize | (Deprecated) the touch size for the delete action icon |
| deleteActionIconBorder | (Deprecated) the border of the delete action icon |
| focusedDeleteActionIconBorder | (Deprecated) the border of the delete action icon when it get focus |
| switcherIconSize | (Deprecated) the size of the switcher icon button was used to switch between list and grid layout |
| switcherIconTouchSize | (Deprecated) the touch size of the switcher icon button was used to switch between list and grid layout |
| actionMenuOffset | offset of position for the drop down action menu on tablet. SeeDropdownMenu |
| gridContainerPaddingValues | the content padding of the grid layout |
| attachmentItemsGridColumn | the column in attachment items grid layout. By default, it was 0 and the presented column was calculated according to the screen's width(2 columns for less than 412.dp and at least 3 columns for width more than 412.dp) |
| attachmentItemGridPaddingValues | (Deprecated) the padding of item in grid layout |
| attachmentItemGridHeight | (Deprecated) the height of the attachment item in grid layout |
| attachmentItemGridShape | (Deprecated) the shape of the attachment item in grid layout |
| attachmentItemGridBorder | (Deprecated) the attachment item border in grid layout |
| focusedAttachmentItemGridBorder | (Deprecated) the attachment item border in grid layout when it was focused |
| gridItemsSpaces | a pair of Dp was used as the grid layout arrangement. The first value was for horizontal arrangement and second was for vertical arrangement |
| gridItemInnerPaddings | the inner paddings for gird item. |
| focusedGridItemShape | the shape of the attachment item which was focused in grid layout |
| gridItemBorder | the attachment item border in grid layout |
| gridItemMaxWidth | the max width of the attachment item in grid layout |
| gridItemThumbnailImageSize | the icon size of the attachment item thumbnail. |
| gridItemThumbnailLabelSpace | the space between the item's thumbnail and item's label in grid mode. |
| focusedGridItemBorder | the attachment item border in grid layout when it was focused |
| actionMenuItemHeight | the height of the action item row in drop down menu |
| actionMenuItemPaddingValues | padding of the action item row in drop down menu |
| actionMenuItemLabelPaddingValues | padding of the action label in drop down menu |
| actionMenuDividerItemHeight | the height of the action item row in drop down menu |
| actionMenuDividerThickness | thickness of the divider in drop down menu |
| actionMenuItemIconSize | the action icon size in drop down menu |
| actionBottomSheetItemIconSize | the action icon size in bottom sheet |
| actionBottomSheetContainerPaddingValues | container padding of actions in bottom sheet |
| actionBottomSheetHeaderRowHeight | height of the header row in bottom sheet |
| actionBottomSheetHeaderRowPaddingValues | padding of the header row in bottom sheet |
| actionBottomSheetDividerItemHeight | height of the divider in bottom sheet |
| actionBottomSheetDividerThickness | thickness of the divider in bottom sheet |
| actionBottomSheetItemHeight | height of the action item row in bottom sheet |
| actionBottomSheetItemPaddingValues | padding of the action item row in bottom sheet |
| actionBottomSheetItemLabelPaddingValues | padding of the action label in bottom sheet |
| maxAttachmentsNumber | the allowed maximum number of attachments |
| bottomSheetBottomPadding | the bottom padding of the bottom sheet for action menu |
| listItemObjectCellStyles | styles used for attachment item row which was presented with [FioriObjectCell](../../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell.md) |
| headerHeight | height of the attachment header. See [FioriHeader](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-header.md) |
| headerStyles | styles used for attachment header. See [FioriHeader](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-header.md) |
