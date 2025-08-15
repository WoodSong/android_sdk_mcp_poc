//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../../index.md)/[WindowAlignmentMarginPosition](../index.md)/[Horizontal](index.md)

# Horizontal

[JVM]\
@Immutable

data class [Horizontal](index.md)(alignment: Alignment.Horizontal, margin: Int) : [MenuPosition.Horizontal](../../-menu-position/-horizontal/index.md)

A [MenuPosition.Horizontal](../../-menu-position/-horizontal/index.md) which horizontally aligns the menu within the window according to the given alignment.

The resulting x position will be coerced so that the menu remains within the area inside the given margin from the left and right edges of the window. If this is not possible, i.e., the menu is too wide, then it is centered horizontally instead.

## Constructors

| | |
|---|---|
| [Horizontal](-horizontal.md) | [JVM]<br>constructor(alignment: Alignment.Horizontal, margin: Int) |

## Functions

| Name | Summary |
|---|---|
| [position](position.md) | [JVM]<br>open override fun [position](position.md)(anchorBounds: IntRect, windowSize: IntSize, menuWidth: Int, layoutDirection: LayoutDirection): Int |
