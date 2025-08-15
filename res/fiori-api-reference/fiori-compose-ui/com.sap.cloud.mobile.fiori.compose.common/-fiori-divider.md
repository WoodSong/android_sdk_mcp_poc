//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](index.md)/[FioriDivider](-fiori-divider.md)

# FioriDivider

[JVM]\

@Composable

fun [FioriDivider](-fiori-divider.md)(padding: [FioriDividerPadding](-fiori-divider-padding/index.md) = FioriDividerPadding.NONE, topPadding: Dp = 7.dp, bottomPadding: Dp = 8.dp, startPadding: Dp = 16.dp, endPadding: Dp = 16.dp, modifier: Modifier = Modifier)

Fiori Divider

#### Parameters

JVM

| | |
|---|---|
| padding | : Enum [FioriDividerPadding](-fiori-divider-padding/index.md), supporting None (no padding), Vertical, Horizontal and Custom |
| topPadding | : Dp |
| bottomPadding | : Dp |
| startPadding | : Dp |
| endPadding | : Dp<br>If padding type is set to None, no padding is applied around the divider. If padding type is set to Vertical, only topPadding and bottomPadding are applied. If padding type is set to Horizontal, only startPadding and endPadding are applied. If padding type is set to Custom, all four paddings can be applied. |
