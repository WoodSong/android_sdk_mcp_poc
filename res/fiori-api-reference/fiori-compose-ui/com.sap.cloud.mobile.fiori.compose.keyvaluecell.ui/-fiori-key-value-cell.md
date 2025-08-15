//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.keyvaluecell.ui](index.md)/[FioriKeyValueCell](-fiori-key-value-cell.md)

# FioriKeyValueCell

[JVM]\

@Composable

fun [FioriKeyValueCell](-fiori-key-value-cell.md)(modifier: Modifier = Modifier, content: [FioriKeyValueCellContent](../com.sap.cloud.mobile.fiori.compose.keyvaluecell.model/-fiori-key-value-cell-content/index.md), maxKeyLines: Int = 1, noPadding: Boolean = false, typography: [FioriKeyValueCellTypography](-fiori-key-value-cell-typography/index.md) = FioriKeyValueCellDefaults.typography(), maxValueLines: Int = Int.MAX_VALUE, keyOverflow: TextOverflow = TextOverflow.Clip, valueOverflow: TextOverflow = TextOverflow.Ellipsis)

Key-Value pair that to be displayed in a cell

The [FioriKeyValueCellTestTags](-fiori-key-value-cell-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier that can be used to shape the cell |
| content | [FioriKeyValueCellContent](../com.sap.cloud.mobile.fiori.compose.keyvaluecell.model/-fiori-key-value-cell-content/index.md) that will be displayed in cell |
| maxKeyLines | Max lines to be applied to the key section. |
| noPadding | If enabled, then there will be no paddings in the cell on each orientation |
| typography | [FioriKeyValueCellTypography](-fiori-key-value-cell-typography/index.md) that will be applied to cell |
| maxValueLines | Max lines to be applied to the value section. |
| keyOverflow | The textOverflow to be applied to the key section. |
| valueOverflow | The textOverflow to be applied to the value section. |
