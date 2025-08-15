//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.keyvaluecell.ui](index.md)/[ExpandableKeyValueCell](-expandable-key-value-cell.md)

# ExpandableKeyValueCell

[JVM]\

@Composable

fun [ExpandableKeyValueCell](-expandable-key-value-cell.md)(modifier: Modifier = Modifier, content: [FioriKeyValueCellContent](../com.sap.cloud.mobile.fiori.compose.keyvaluecell.model/-fiori-key-value-cell-content/index.md), expanded: Boolean = false, maxKeyLines: Int = 1, maxLines: Int = 6, noPadding: Boolean = false, color: [FioriKeyValueCellColor](-fiori-key-value-cell-color/index.md) = FioriKeyValueCellDefaults.color(), typography: [FioriKeyValueCellTypography](-fiori-key-value-cell-typography/index.md) = FioriKeyValueCellDefaults.typography(), onExpandingStateChange: (Boolean) -&gt; Unit = {})

Cell that will be clipped if value content overflows the limited line

The [FioriKeyValueCellTestTags](-fiori-key-value-cell-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier that shapes the cell |
| content | [FioriKeyValueCellContent](../com.sap.cloud.mobile.fiori.compose.keyvaluecell.model/-fiori-key-value-cell-content/index.md) that will be displayed in cell |
| expanded | True to expand the cell, false to collapse |
| maxKeyLines | Max lines to be applied to the key section. |
| maxLines | MaxLines to display cell content |
| noPadding | If enabled, then there will be no paddings in the cell on each orientation |
| color | [FioriKeyValueCellColor](-fiori-key-value-cell-color/index.md) that will be applied to cell |
| typography | [FioriKeyValueCellTypography](-fiori-key-value-cell-typography/index.md) that will be applied to     cell |
| onExpandingStateChange | Callback that will be triggered if user     click on the expand button or the whole cell. New expanding state     will be parceled as parameter of the callback |
