//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.cardcell.ui](index.md)/[FioriCardCellList](-fiori-card-cell-list.md)

# FioriCardCellList

[JVM]\

@Composable

fun [FioriCardCellList](-fiori-card-cell-list.md)(modifier: Modifier = Modifier, cellList: List&lt;[FioriCardCellData](../com.sap.cloud.mobile.fiori.compose.cardcell.model/-fiori-card-cell-data/index.md)&gt;, onClick: (Int, [FioriCardCellData](../com.sap.cloud.mobile.fiori.compose.cardcell.model/-fiori-card-cell-data/index.md)) -&gt; Unit? = { _, cellCommonData -&gt;
        cellCommonData.setDisplayReadIndicator(false)
    }, colors: [FioriObjectCellColors](../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-colors/index.md) = FioriObjectCellDefaults.colors(), textStyles: [FioriObjectCellTextStyles](../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-text-styles/index.md) = FioriObjectCellDefaults.textStyles(), styles: [FioriObjectCellStyles](../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-styles/index.md) = FioriObjectCellDefaults.styles(), cellType: [CellType](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-cell-type/index.md) = CellType.CARD)

The [FioriObjectCellTestTags](../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier to be assigned to FioriCardCell |
| cellList | A list of object that represents the data to display on the FioriCardCellList. |
| onClick | : Lambda function when user click on CardCell |
| colors | [FioriObjectCellColors](../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-colors/index.md) that will be used to determine the color of the Cell parts . See [FioriObjectCellDefaults.colors](../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-defaults/colors.md) to customize |
| textStyles | [FioriObjectCellTextStyles](../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-text-styles/index.md) that will be used to determine the text style of the Cell  parts . See [FioriObjectCellDefaults.textStyles](../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-defaults/text-styles.md) to customize |
| styles | [FioriObjectCellStyles](../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-styles/index.md) that will be used to determine the style of the Cell  parts . E,g, the padding, height. See [FioriObjectCellDefaults.styles](../com.sap.cloud.mobile.fiori.compose.objectcell.ui/-fiori-object-cell-defaults/styles.md) to customize |
