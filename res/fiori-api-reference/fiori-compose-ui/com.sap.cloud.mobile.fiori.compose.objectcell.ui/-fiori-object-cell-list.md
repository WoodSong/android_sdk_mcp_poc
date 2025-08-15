//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.ui](index.md)/[FioriObjectCellList](-fiori-object-cell-list.md)

# FioriObjectCellList

[JVM]\

@Composable

fun [FioriObjectCellList](-fiori-object-cell-list.md)(modifier: Modifier = Modifier, cellList: List&lt;[FioriObjectCellData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-object-cell-data/index.md)&gt;, loadMore: () -&gt; Unit? = null, onSwipeToStart: (Int, [FioriObjectCellData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-object-cell-data/index.md)) -&gt; Unit? = null, onSwipeToStartIcon: Painter = PainterBuilder.build(
        icon = FioriIcon(resId = R.drawable.ic_sap_icon_delete_filled)
    ), onSwipeToEnd: (Int, [FioriObjectCellData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-object-cell-data/index.md)) -&gt; Unit? = null, onSwipeToEndIcon: Painter = PainterBuilder.build(
        icon = FioriIcon(resId = R.drawable.ic_sap_icon_add)
    ), onClick: (Int, [FioriObjectCellData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-object-cell-data/index.md)) -&gt; Unit? = { _, cellCommonData -&gt;
        cellCommonData.setDisplayReadIndicator(false)
    }, onLongPress: (Int, [FioriObjectCellData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-fiori-object-cell-data/index.md)) -&gt; Unit? = null, progress: @Composable() -&gt; Unit? = {
        CircularProgressIndicator(
            modifier = Modifier.size(FioriObjectCellDefaults.styles().actionButtonSize()),
            color = FioriObjectCellDefaults.colors().progressIndicatorColor()
        )
    }, colors: [FioriObjectCellColors](-fiori-object-cell-colors/index.md) = FioriObjectCellDefaults.colors(), textStyles: [FioriObjectCellTextStyles](-fiori-object-cell-text-styles/index.md) = FioriObjectCellDefaults.textStyles(), styles: [FioriObjectCellStyles](-fiori-object-cell-styles/index.md) = FioriObjectCellDefaults.styles())

A composable function that displays a series of FioriObjectCell in a vertically scrollable column.

The [FioriObjectCellTestTags](-fiori-object-cell-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier of the LazyColumn |
| cellList | The FioriObjectCell List data need to display |
| loadMore | This lambda will called when LazyColumn's index >= (cellList's size-[FioriObjectCellStyles.startToLoad](-fiori-object-cell-styles/start-to-load.md)) |
| onSwipeToStart | The function will called when swipe to start,two parameter:index id of swipe element in list and the swipe element |
| onSwipeToEnd | The function will called when swipe to end,two parameter:index id of swipe element in list and the swipe element |
| onSwipeToStartIcon | The icon define of swipe to start |
| onSwipeToEndIcon | The icon define of swipe to end |
| onLongPress | The function when long press the items |
| progress | The progress lambda to display in the action area. |
| colors | [FioriObjectCellColors](-fiori-object-cell-colors/index.md) that will be used to determine the color of the Cell parts . See [FioriObjectCellDefaults.colors](-fiori-object-cell-defaults/colors.md) to customize |
| textStyles | [FioriObjectCellTextStyles](-fiori-object-cell-text-styles/index.md) that will be used to determine the text style of the Cell  parts . See [FioriObjectCellDefaults.textStyles](-fiori-object-cell-defaults/text-styles.md) to customize |
| styles | [FioriObjectCellStyles](-fiori-object-cell-styles/index.md) that will be used to determine the style of the Cell  parts . E,g, the padding, height. See [FioriObjectCellDefaults.styles](-fiori-object-cell-defaults/styles.md) to customize |
