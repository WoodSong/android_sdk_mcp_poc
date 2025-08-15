//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../../index.md)/[AnchorAlignmentOffsetPosition](../index.md)/[Vertical](index.md)

# Vertical

[JVM]\
@Immutable

data class [Vertical](index.md)(menuAlignment: Alignment.Vertical, anchorAlignment: Alignment.Vertical, offset: Int) : [MenuPosition.Vertical](../../-menu-position/-vertical/index.md)

A [MenuPosition.Vertical](../../-menu-position/-vertical/index.md) which vertically aligns the given menuAlignment with the given anchorAlignment.

## Constructors

| | |
|---|---|
| [Vertical](-vertical.md) | [JVM]<br>constructor(menuAlignment: Alignment.Vertical, anchorAlignment: Alignment.Vertical, offset: Int) |

## Functions

| Name | Summary |
|---|---|
| [position](position.md) | [JVM]<br>open override fun [position](position.md)(anchorBounds: IntRect, windowSize: IntSize, menuHeight: Int): Int |
