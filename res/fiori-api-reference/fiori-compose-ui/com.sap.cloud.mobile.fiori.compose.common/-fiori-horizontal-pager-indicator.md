//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](index.md)/[FioriHorizontalPagerIndicator](-fiori-horizontal-pager-indicator.md)

# FioriHorizontalPagerIndicator

[JVM]\

@Composable

fun [FioriHorizontalPagerIndicator](-fiori-horizontal-pager-indicator.md)(pagerState: PagerState, pageCount: Int, modifier: Modifier = Modifier, pageIndexMapping: (Int) -&gt; Int = { it }, activeColor: Color = LocalContentColor.current.copy(alpha = LocalContentAlpha.current), inactiveColor: Color = activeColor.copy(ContentAlpha.disabled), indicatorWidth: Dp = 8.dp, indicatorHeight: Dp = indicatorWidth, spacing: Dp = indicatorWidth, indicatorShape: Shape = CircleShape)

A horizontally laid out indicator for a HorizontalPager, representing the currently active page and total pages drawn using a Shape.

This element allows the setting of the [indicatorShape](-fiori-horizontal-pager-indicator.md), which defines how the indicator is visually represented.

#### Parameters

JVM

| | |
|---|---|
| pagerState | the state object of your pager to be used to observe the list's state. |
| pageCount | the size of indicators should be displayed. |
| modifier | the modifier to apply to this layout. |
| pageIndexMapping | describe how to get the position of active indicator by the giving page from PagerState.currentPage, if [pageCount](-fiori-horizontal-pager-indicator.md) is not equals to PagerState.pageCount. |
| activeColor | the color of the active Page indicator |
| inactiveColor | the color of page indicators that are inactive. This defaults to [activeColor](-fiori-horizontal-pager-indicator.md) with the alpha component set to the ContentAlpha.disabled. |
| indicatorWidth | the width of each indicator in Dp. |
| indicatorHeight | the height of each indicator in Dp. Defaults to [indicatorWidth](-fiori-horizontal-pager-indicator.md). |
| spacing | the spacing between each indicator in Dp. |
| indicatorShape | the shape representing each indicator. This defaults to CircleShape. |
