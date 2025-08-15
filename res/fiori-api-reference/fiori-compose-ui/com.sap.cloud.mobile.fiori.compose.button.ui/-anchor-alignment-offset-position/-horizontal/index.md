//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../../index.md)/[AnchorAlignmentOffsetPosition](../index.md)/[Horizontal](index.md)

# Horizontal

[JVM]\
@Immutable

data class [Horizontal](index.md)(menuAlignment: Alignment.Horizontal, anchorAlignment: Alignment.Horizontal, offset: Int) : [MenuPosition.Horizontal](../../-menu-position/-horizontal/index.md)

A [MenuPosition.Horizontal](../../-menu-position/-horizontal/index.md) which horizontally aligns the given menuAlignment with the given anchorAlignment.

The given offset is LayoutDirection-aware. It will be added to the resulting x position for LayoutDirection.Ltr and subtracted for LayoutDirection.Rtl.

## Constructors

| | |
|---|---|
| [Horizontal](-horizontal.md) | [JVM]<br>constructor(menuAlignment: Alignment.Horizontal, anchorAlignment: Alignment.Horizontal, offset: Int) |

## Functions

| Name | Summary |
|---|---|
| [position](position.md) | [JVM]<br>open override fun [position](position.md)(anchorBounds: IntRect, windowSize: IntSize, menuWidth: Int, layoutDirection: LayoutDirection): Int |
