//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.ui](../index.md)/[FioriObjectCellDefaults](index.md)/[styles](styles.md)

# styles

[JVM]\

@Composable

fun [styles](styles.md)(unreadIconSize: Dp = 8.dp, attributeIconSize: Dp = 18.dp, actionButtonSize: Dp = 24.dp, actionButtonTouchArea: Dp = 32.dp, marginsWidth: Dp = getHorizontalPaddingBasedOnWindowWidthSize(), iconStackWidthPadding: Dp = 40.dp, iconStackEndPadding: Dp = 16.dp, iconStackBetweenPadding: Dp = 5.dp, iconStackSize: Dp = 18.dp, avatarToHeadlinePadding: Dp = 16.dp, objectCellEndPadding: Dp = if (isWindowWidthCompact()) 10.dp else 18.dp, objectCellTopPadding: Dp = 10.dp, objectCellBottomPadding: Dp = 10.dp, headlineEndPadding: Dp = 0.dp, headlineStartPadding: Dp = 0.dp, subheadlineStartPadding: Dp = 0.dp, subheadlineEndPadding: Dp = 0.dp, actionButtonBeforePadding: Dp = 8.dp, progressBeforePadding: Dp = 8.dp, avatarStackAbovePadding: Dp = 10.dp, cellColumnBetweenPadding: Dp = 8.dp, statusBetweenPadding: Dp = 2.dp, headlineColumnToStatusColumn: Dp = 16.dp, headlineColumnToDescriptionInTablet: Dp = 24.dp, iconStackDisplayNumber: Int = 2, headlineDisplayLineMaxNumber: Int = 1, subheadlineDisplayLineMaxNumber: Int = 1, footnoteDisplayLineMaxNumber: Int = 1, descriptionDisplayLineMaxNumber: Int = 3, statusDisplayLineMaxNumber: Int = 1, avatarWeight: Float = 1.0f, tagHorizontalSpacing: Dp = 8.dp, tagVerticalSpacing: Dp = 8.dp, tagTextHorizontalPadding: Dp = 8.dp, tagHeight: Dp = 24.dp, tagRoundedCornerShape: Dp = 24.dp, headlineColumnWeight: Float = 2.0f, statusColumnWeightPhone: Float = 1.0f, statusColumnWeightTablet: Float = 1.0f, descriptionTabletWeight: Float = 2.0f, attributeIconsBetweenPadding: Dp = 8.dp, statusIconSize: Dp = 18.dp, avatarBorder: Dp = 1.dp, avatarSize: Dp = 40.dp, avatarRoundedCornerShape: Dp = 8.dp, avatarBadgeSize: Dp = 10.dp, avatarStackBetweenPadding: Dp = (-4).dp, avatarAreaSize: Dp = 40.dp, contactActionBetweenPadding: Dp = 20.dp, swipeUntilThreshold: Dp = 100.dp, swipeToEnd: [SwipeRelease](../-swipe-release/index.md) = SwipeRelease.RESET, swipeToStart: [SwipeRelease](../-swipe-release/index.md) = SwipeRelease.EXTEND, divider: Boolean = false, talkBackEnable: Boolean = true, avatarAlignMode: [AvatarAlign](../-avatar-align/index.md) = AvatarAlign.DEFAULT, singleLineAlignMode: [SingleLineAlign](../-single-line-align/index.md) = SingleLineAlign.CENTER, startToLoad: Int = 5, paddingSize: Dp = getHorizontalPaddingBasedOnWindowWidthSize(), verticalPaddingInBlock1: Dp = 4.dp, verticalPaddingBetweenBlock1AndBlock2: Dp = 4.dp, verticalPaddingInBlock2: Dp = 4.dp, rightAccessoryLine: Int = 3, subheadlineBlock: [BlockArea](../-block-area/index.md) = BlockArea.BLOCK1, subheadlineOrder: Int = 1, footnoteBlock: [BlockArea](../-block-area/index.md) = BlockArea.BLOCK1, footnoteOrder: Int = 2, descriptionBlockInPhone: [BlockArea](../-block-area/index.md) = BlockArea.BLOCK2, descriptionOrder: Int = 1, tagBlock: [BlockArea](../-block-area/index.md) = BlockArea.BLOCK2, tagOrder: Int = 2, avatarStackBlock: [BlockArea](../-block-area/index.md) = BlockArea.BLOCK2, avatarStackOrder: Int = 3, ratingsStackBlock: [BlockArea](../-block-area/index.md) = BlockArea.BLOCK2, ratingsOrder: Int = 4, statusInfoBlock: [BlockArea](../-block-area/index.md) = BlockArea.RIGHTACCESSORY, statusInfoOrder: Int = 1, attributeBlock: [BlockArea](../-block-area/index.md) = BlockArea.RIGHTACCESSORY, attributeOrder: Int = 2, overflowActionBlock: [BlockArea](../-block-area/index.md) = BlockArea.RIGHTACCESSORY, overflowActionOrder: Int = 3, actionButtonBlock: [BlockArea](../-block-area/index.md) = BlockArea.RIGHTACCESSORY, actionButtonOrder: Int = 1, kpiBlock: [BlockArea](../-block-area/index.md) = BlockArea.RIGHTACCESSORY, kpiOrder: Int = 4, labelButtonBlock: [BlockArea](../-block-area/index.md) = BlockArea.RIGHTACCESSORY, labelButtonOrder: Int = 5, kpiStyle: [FioriNumericKpiStyles](../../com.sap.cloud.mobile.fiori.compose.kpi.ui/-fiori-numeric-kpi-styles/index.md) = FioriNumericKpiDefaults.styles(size = FioriNumericKpiSize.SMALL), focusWidth: Dp = 2.dp, focusable: Boolean = true): [FioriObjectCellStyles](../-fiori-object-cell-styles/index.md)

#### Parameters

JVM

| | |
|---|---|
| unreadIconSize | The size of unread icon |
| attributeIconSize | The size of icon in attribute |
| actionButtonSize | The size of icon button |
| actionButtonTouchArea | The touch area of icon button |
| marginsWidth | The width of margin which hold the unread icon |
| iconStackWidthPadding | The width of iconStack |
| iconStackEndPadding | The padding after iconStack |
| iconStackBetweenPadding | The vertical height between each icon in iconStack |
| iconStackSize | The icon size by default defined in icon stack |
| avatarToHeadlinePadding | The padding between avatar and headline |
| objectCellEndPadding | The ending padding in the FioriObjectCell,the last element to end |
| objectCellTopPadding | The headline padding to top of cell |
| objectCellBottomPadding | The bottom padding of cell |
| headlineEndPadding | The headline padding to the end of headline area,by default it is 0 |
| headlineStartPadding | The start padding of headline in headline area,by default is 0 |
| subheadlineStartPadding | The start padding of the subheadline in the subheadline area,by default i0 |
| subheadlineEndPadding | The end padding of the subheadline in subheadline area |
| actionButtonBeforePadding | The padding before the actionButton |
| avatarStackAbovePadding | The padding above the avatar stack area |
| cellColumnBetweenPadding | The padding between each item in object column such like headline to subheadline |
| statusBetweenPadding | The padding between status and status label |
| headlineColumnToStatusColumn | The padding between headline column to status/attributeIcons column |
| headlineColumnToDescriptionInTablet | The padding above the description |
| iconStackDisplayNumber | The max display number of elements in iconStack |
| headlineDisplayLineMaxNumber | The max display lines of headline |
| subheadlineDisplayLineMaxNumber | The max display line in subheadline |
| footnoteDisplayLineMaxNumber | The max display line of footnote |
| descriptionDisplayLineMaxNumber | The max display line of description |
| statusDisplayLineMaxNumber | The max display line of status |
| avatarWeight | The weight of avatar |
| headlineColumnWeight | the weight of headline |
| tagHorizontalSpacing | the padding between each tag horizontal |
| tagHeight | the Tag height |
| tagVerticalSpacing | The padding vertical in tag |
| tagTextHorizontalPadding | The padding apply for text to left and right edge of tag |
| tagRoundedCornerShape | The corner radius of tag |
| statusColumnWeightPhone | The weight of status/substatus/attributeIcons weight in Phone |
| statusColumnWeightTablet | The weight of status/substatus/attributeIcons weight in Tablet |
| descriptionTabletWeight | The weight of description when in tablet |
| attributeIconsBetweenPadding | The padding between each attributeIcons |
| statusIconSize | The size of status icon |
| avatarBorder | The border size in avatar |
| avatarSize | The size of avatar |
| avatarRoundedCornerShape | The corner shape of avatar |
| avatarBadgeSize | The badge size in avatar area |
| avatarStackBetweenPadding | The padding between each avatar in avatar stack when avatar type is group |
| avatarAreaSize | The size of avatar area. |
| contactActionBetweenPadding | The padding between action in contact cell |
| swipeUntilThreshold | The padding need to drag to make the swipeaction run. |
| swipeToEnd | The swipe action will go to end when release |
| swipeToStart | The swipe action will go to start when release |
| divider | The divider between each object cell |
| talkBackEnable | Enable the google talkback to read text of each attribute of cell,otherwise talkback will read the contentDescription of data class |
| avatarAlignMode | The align mode of avatar ,avatar will be top vertical align by default |
| singleLineAlignMode | The align mode of headline ,headline will be CenterVertically when only have headline in headline/subheadline/footnote column by default |
| startToLoad | if FioriObjectCellList's index >= (cellList's size-startToLoad), then the loadMore lambda will be called in FioriObjectCellList |
| paddingSize | This padding can be used as the left or right padding for any compose. |
| verticalPaddingInBlock1 | The vertical padding used in block 1 of the cell layout. |
| verticalPaddingBetweenBlock1AndBlock2 | The vertical padding used between block1 and block2. |
| verticalPaddingInBlock2 | The vertical padding used in block 2 of the cell layout. |
| rightAccessoryLine | The maximum number of lines for the right accessory. |
| subheadlineBlock | Defines the block area for the subheadline content. |
| subheadlineOrder | The display order for the subheadline within its block. |
| footnoteBlock | Defines the block area for the footnote content. |
| footnoteOrder | The display order for the footnote within its block. |
| descriptionBlockInPhone | Defines the block area for the description content. |
| descriptionOrder | The display order for the description within its block. |
| tagBlock | Defines the block area for the tag content. |
| tagOrder | The display order for the tag within its block. |
| avatarStackBlock | Defines the block area for the avatar stack. |
| avatarStackOrder | The display order for the avatar stack within its block. |
| ratingsStackBlock | Defines the block area for the ratings stack. |
| ratingsOrder | The display order for the ratings stack within its block. |
| statusInfoBlock | Defines the block area for the status information. |
| statusInfoOrder | The display order for the status information within its block. |
| attributeBlock | Defines the block area for the attribute icons. |
| attributeOrder | The display order for the attribute icons within its block. |
| overflowActionBlock | Defines the block area for the overflow action items. |
| overflowActionOrder | The display order for the overflow action items within its block. |
| actionButtonBlock | Defines the block area for the action button. |
| actionButtonOrder | The display order for the action button within its block. |
| kpiBlock | Defines the block area for the KPI (Key Performance Indicator) information. |
| kpiOrder | The display order for the KPI within its block. |
| labelButtonBlock | Defines the block area for the label button. |
| labelButtonOrder | The display order for the label button within its block. |
| kpiStyle | Defines the style for the KPI information. |
| focusWidth | The width of the focus border around the cell when it is focused. |
| focusable | Indicates whether the cell is focusable or not. If true, the cell can receive focus and respond to user interactions. |
