//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../index.md)/[MenuPosition](index.md)

# MenuPosition

[JVM]\
@Stable

object [MenuPosition](index.md)

## Types

| Name | Summary |
|---|---|
| [Horizontal](-horizontal/index.md) | [JVM]<br>@Stable<br>fun interface [Horizontal](-horizontal/index.md)<br>An interface to calculate the horizontal position of a menu with respect to its anchor, window, and layout direction. The returned x-coordinate is relative to the window. |
| [Vertical](-vertical/index.md) | [JVM]<br>@Stable<br>fun interface [Vertical](-vertical/index.md)<br>An interface to calculate the vertical position of a menu with respect to its anchor and window. The returned y-coordinate is relative to the window. |

## Functions

| Name | Summary |
|---|---|
| [bottomToAnchorTop](bottom-to-anchor-top.md) | [JVM]<br>fun [bottomToAnchorTop](bottom-to-anchor-top.md)(offset: Int = 0): [MenuPosition.Vertical](-vertical/index.md)<br>Returns a [MenuPosition.Vertical](-vertical/index.md) which aligns the bottom of the menu to the top of the anchor. |
| [bottomToWindowBottom](bottom-to-window-bottom.md) | [JVM]<br>fun [bottomToWindowBottom](bottom-to-window-bottom.md)(margin: Int = 0): [MenuPosition.Vertical](-vertical/index.md)<br>Returns a [MenuPosition.Vertical](-vertical/index.md) which aligns the bottom of the menu to the bottom of the window. |
| [centerToAnchorTop](center-to-anchor-top.md) | [JVM]<br>fun [centerToAnchorTop](center-to-anchor-top.md)(offset: Int = 0): [MenuPosition.Vertical](-vertical/index.md)<br>Returns a [MenuPosition.Vertical](-vertical/index.md) which aligns the center of the menu to the top of the anchor. |
| [endToAnchorEnd](end-to-anchor-end.md) | [JVM]<br>fun [endToAnchorEnd](end-to-anchor-end.md)(offset: Int = 0): [MenuPosition.Horizontal](-horizontal/index.md)<br>Returns a [MenuPosition.Horizontal](-horizontal/index.md) which aligns the end of the menu to the end of the anchor. |
| [leftToWindowLeft](left-to-window-left.md) | [JVM]<br>fun [leftToWindowLeft](left-to-window-left.md)(margin: Int = 0): [WindowAlignmentMarginPosition.Horizontal](../-window-alignment-margin-position/-horizontal/index.md)<br>Returns a [MenuPosition.Horizontal](-horizontal/index.md) which aligns the left of the menu to the left of the window. |
| [rightToWindowRight](right-to-window-right.md) | [JVM]<br>fun [rightToWindowRight](right-to-window-right.md)(margin: Int = 0): [WindowAlignmentMarginPosition.Horizontal](../-window-alignment-margin-position/-horizontal/index.md)<br>Returns a [MenuPosition.Horizontal](-horizontal/index.md) which aligns the right of the menu to the right of the window. |
| [startToAnchorStart](start-to-anchor-start.md) | [JVM]<br>fun [startToAnchorStart](start-to-anchor-start.md)(offset: Int = 0): [MenuPosition.Horizontal](-horizontal/index.md)<br>Returns a [MenuPosition.Horizontal](-horizontal/index.md) which aligns the start of the menu to the start of the anchor. |
| [topToAnchorBottom](top-to-anchor-bottom.md) | [JVM]<br>fun [topToAnchorBottom](top-to-anchor-bottom.md)(offset: Int = 0): [MenuPosition.Vertical](-vertical/index.md)<br>Returns a [MenuPosition.Vertical](-vertical/index.md) which aligns the top of the menu to the bottom of the anchor. |
| [topToWindowTop](top-to-window-top.md) | [JVM]<br>fun [topToWindowTop](top-to-window-top.md)(margin: Int = 0): [MenuPosition.Vertical](-vertical/index.md)<br>Returns a [MenuPosition.Vertical](-vertical/index.md) which aligns the top of the menu to the top of the window. |
