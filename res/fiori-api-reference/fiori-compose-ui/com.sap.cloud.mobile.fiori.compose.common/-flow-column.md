//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](index.md)/[FlowColumn](-flow-column.md)

# FlowColumn

[JVM]\

@Composable

fun [FlowColumn](-flow-column.md)(modifier: Modifier = Modifier, mainAxisSize: [SizeMode](-size-mode/index.md) = SizeMode.Wrap, mainAxisAlignment: [FlowMainAxisAlignment](index.md#2145607929%2FClasslikes%2F1885615859) = MainAxisAlignment.Start, mainAxisSpacing: Dp = 0.dp, crossAxisAlignment: [FlowCrossAxisAlignment](-flow-cross-axis-alignment/index.md) = FlowCrossAxisAlignment.Start, crossAxisSpacing: Dp = 0.dp, lastLineMainAxisAlignment: [FlowMainAxisAlignment](index.md#2145607929%2FClasslikes%2F1885615859) = mainAxisAlignment, content: @Composable() -&gt; Unit)

A composable that places its children in a vertical flow. Unlike Column, if the vertical space is too small to put all the children in one column, multiple columns may be used.

Note that just like Column, flex values cannot be used with [FlowColumn](-flow-column.md).

#### Parameters

JVM

| | |
|---|---|
| modifier | The modifier to be applied to the FlowColumn. |
| mainAxisSize | The size of the layout in the main axis direction. |
| mainAxisAlignment | The alignment of each column's children in the main axis direction. |
| mainAxisSpacing | The main axis spacing between the children of each column. |
| crossAxisAlignment | The alignment of each column's children in the cross axis direction. |
| crossAxisSpacing | The cross axis spacing between the columns of the layout. |
| lastLineMainAxisAlignment | Overrides the main axis alignment of the last column. |
