//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](index.md)/[FioriFlowRow](-fiori-flow-row.md)

# FioriFlowRow

[JVM]\

@Composable

fun [FioriFlowRow](-fiori-flow-row.md)(modifier: Modifier = Modifier, innerVerticalSpacing: Dp = 0.dp, body: @Composable[FioriFlowRowScope](-fiori-flow-row-scope/index.md).() -&gt; Unit)

A flow row layout that has following capabilities:

1. 
   The children are placed in horizontal direction as a row.
2. 
   The children will be wrapped into a new row automatically if the row exceeds the max width constraint.
3. 
   You can insert a separator between each child element by applying Modifier.separator(true) to a Text with separator character.
4. 
   The separators will be skipped at the start of a row or at the end of a row.
5. 
   The consecutive separators between each child will be skipped and only show one separator.

#### Parameters

JVM

| | |
|---|---|
| modifier | The modifier to be applied to the Layout. |
| innerVerticalSpacing | : The inner vertical spacing between each row. |

[JVM]\

@Composable

fun [FioriFlowRow](-fiori-flow-row.md)(verticalAlignment: Alignment.Vertical, modifier: Modifier = Modifier, innerVerticalSpacing: Dp = 0.dp, body: @Composable[FioriFlowRowScope](-fiori-flow-row-scope/index.md).() -&gt; Unit)

A flow row layout that has following capabilities:

1. 
   The children are placed in horizontal direction as a row.
2. 
   The children will be wrapped into a new row automatically if the row exceeds the max width constraint.
3. 
   You can insert a separator between each child element by applying Modifier.separator(true) to a Text with separator character.
4. 
   The separators will be skipped at the start of a row or at the end of a row.
5. 
   The consecutive separators between each child will be skipped and only show one separator.

#### Parameters

JVM

| | |
|---|---|
| verticalAlignment | The vertical alignment of the children in the Layout. |
| modifier | The modifier to be applied to the Layout. |
| innerVerticalSpacing | : The inner vertical spacing between each row. |
