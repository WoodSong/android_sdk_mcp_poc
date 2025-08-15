//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.ui](../index.md)/[FioriCollectionViewDefault](index.md)/[styles](styles.md)

# styles

[JVM]\

@Composable

fun [styles](styles.md)(marginLineLayout: Dp = getHorizontalPaddingBasedOnWindowWidthSize(), marginGridLayout: Dp = getHorizontalPaddingBasedOnWindowWidthSize(), headerLabelHeight: Dp = 48.dp, belowPaddingGridLayout: Dp = 16.dp, minWidth: Dp = 112.dp, maxWidth: Dp = 200.dp, headerToAvatar: Dp = 0.dp, avatarAreaSizeContactPhone: Dp = 80.dp, avatarAreaSizeContactTablet: Dp = 96.dp, avatarToHeadlineInContact: Dp = 4.dp, avatarToHeadlineInObject: Dp = 8.dp, iconSize: Dp = 48.dp, headlineHeight: Dp = Dp.Unspecified, subheadlineHeight: Dp = Dp.Unspecified, attributeHeight: Dp = Dp.Unspecified, collectionViewWidth: Dp = 128.dp, paddingBetween: Dp = 16.dp, paddingAboveFooterButton: Dp = 12.dp, avatarRoundedCornerShape: Dp = 16.dp, footHeight: Dp = 56.dp, footButtonHeight: Dp = 40.dp, headlineLines: Int = 1, subheadlineLines: Int = 1, attributeLine: Int = 1, endItemInLineLayoutColorAlpha: Float = 0.0f, swipeIgnoreMarginInLineLayout: Boolean = true, endItemInLineLayoutPadding: Dp = 0.dp, paddingSize: Dp = getHorizontalPaddingBasedOnWindowWidthSize(), fixedHeader: Boolean = true): [FioriCollectionViewStyles](../-fiori-collection-view-styles/index.md)

This composable sets the styles for the FioriCollectionView

#### Parameters

JVM

| | |
|---|---|
| marginLineLayout | This is the padding at the start of collection view when line layout |
| marginGridLayout | This is the padding at the start of collection view when grid layout |
| headerLabelHeight | This is the height of the header label |
| belowPaddingGridLayout | This is the height of the padding below the grid layout |
| minWidth | This is the minimum padding of collection item's width when is object type |
| maxWidth | This is the maximum padding of collection item's width when is object type |
| headerToAvatar | This is the padding between header to avatar |
| avatarAreaSizeContactPhone | This is avatar size padding of contact type in phone |
| avatarAreaSizeContactTablet | This is avatar size padding of contact type in tablet |
| avatarToHeadlineInContact | This is the space between the avatar and headline with contact type |
| avatarToHeadlineInObject | This is the space between the avatar and headline with object type |
| iconSize | This is the icon size of avatar when object type |
| headlineHeight | This is the height of the headline |
| subheadlineHeight | This is the height of the subheadline |
| attributeHeight | This is the height of the attribute |
| collectionViewWidth | This is the width of the collection view |
| paddingBetween | This is the padding between each element in line and grid layout |
| paddingAboveFooterButton | This is the padding above see all |
| avatarRoundedCornerShape | This is the corner padding when avatar shape is roundCorner |
| footHeight | The foot area height of collection view when in line mode |
| footButtonHeight | The foot button height of collection view when in line mode |
| headlineLines | This is the number of headline lines |
| subheadlineLines | This is the number of subheadline lines |
| attributeLine | This is the number of attribute lines |
| endItemInLineLayoutColorAlpha | This is the alpha color defined for the shadow on the last item in the lazy row,the default value is 0.5f |
| swipeIgnoreMarginInLineLayout | If this value is set to true, swipe in line layout will ignore the margin. This means items in a row can swipe to the start or end of the screen. |
| endItemInLineLayoutPadding | This is the padding defined for the shadow on the last item in the lazy row. |
| paddingSize | This padding can be used as the left or right padding for any compose |
| fixedHeader | This is the boolean value to set the header fixed or not when scroll the page in grid view |
