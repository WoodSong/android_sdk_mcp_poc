//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../../index.md)/[WindowAlignmentMarginPosition](../index.md)/[Vertical](index.md)

# Vertical

[JVM]\
@Immutable

data class [Vertical](index.md)(alignment: Alignment.Vertical, margin: Int) : [MenuPosition.Vertical](../../-menu-position/-vertical/index.md)

A [MenuPosition.Vertical](../../-menu-position/-vertical/index.md) which vertically aligns the menu within the window according to the given alignment.

The resulting y position will be coerced so that the menu remains within the area inside the given margin from the top and bottom edges of the window. If this is not possible, i.e., the menu is too tall, then it is centered vertically instead.

## Constructors

| | |
|---|---|
| [Vertical](-vertical.md) | [JVM]<br>constructor(alignment: Alignment.Vertical, margin: Int) |

## Functions

| Name | Summary |
|---|---|
| [position](position.md) | [JVM]<br>open override fun [position](position.md)(anchorBounds: IntRect, windowSize: IntSize, menuHeight: Int): Int |
