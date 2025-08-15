//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](index.md)/[FlowRow](-flow-row.md)

# FlowRow

[JVM]\

@Composable

fun [FlowRow](-flow-row.md)(modifier: Modifier = Modifier, mainAxisSize: [SizeMode](-size-mode/index.md) = SizeMode.Wrap, mainAxisAlignment: [FlowMainAxisAlignment](index.md#2145607929%2FClasslikes%2F1885615859) = MainAxisAlignment.Start, mainAxisSpacing: Dp = 0.dp, crossAxisAlignment: [FlowCrossAxisAlignment](-flow-cross-axis-alignment/index.md) = FlowCrossAxisAlignment.Start, crossAxisSpacing: Dp = 0.dp, lastLineMainAxisAlignment: [FlowMainAxisAlignment](index.md#2145607929%2FClasslikes%2F1885615859) = mainAxisAlignment, maxLines: Int = 2, content: @Composable() -&gt; Unit)

A composable that places its children in a horizontal flow. Unlike Row, if the horizontal space is too small to put all the children in one row, multiple rows may be used.

Note that just like Row, flex values cannot be used with [FlowRow](-flow-row.md).

#### Parameters

JVM

| | |
|---|---|
| modifier | The modifier to be applied to the FlowRow. |
| mainAxisSize | The size of the layout in the main axis direction. |
| mainAxisAlignment | The alignment of each row's children in the main axis direction. |
| mainAxisSpacing | The main axis spacing between the children of each row. |
| crossAxisAlignment | The alignment of each row's children in the cross axis direction. |
| crossAxisSpacing | The cross axis spacing between the rows of the layout. |
| lastLineMainAxisAlignment | Overrides the main axis alignment of the last row. |
