//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.ui](index.md)/[FioriObjectCellContent](-fiori-object-cell-content.md)

# FioriObjectCellContent

[JVM]\

@Composable

fun [FioriObjectCellContent](-fiori-object-cell-content.md)(modifier: Modifier = Modifier, cellData: [CellCommonData](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-cell-common-data/index.md), index: Int = 0, displayDivider: Boolean = true, onClick: () -&gt; Unit?, onLongPress: () -&gt; Unit?, progress: @Composable() -&gt; Unit? = null, cellType: [CellType](../com.sap.cloud.mobile.fiori.compose.objectcell.model/-cell-type/index.md), colors: [FioriObjectCellColors](-fiori-object-cell-colors/index.md) = FioriObjectCellDefaults.colors(), textStyles: [FioriObjectCellTextStyles](-fiori-object-cell-text-styles/index.md) = FioriObjectCellDefaults.textStyles(), styles: [FioriObjectCellStyles](-fiori-object-cell-styles/index.md) = FioriObjectCellDefaults.styles(), fioriCellContentState: [FioriCellContentState](-fiori-cell-content-state/index.md) = rememberFioriCellContentState())

The composable function that draws an FioriObjectCell based on the converted FioriObjectCellUiState object. It breaks the FioriObjectCell layout into subsections including: Avatar, Headline, Subheadline,Tags,Caption and Attributes. Each of these subsections is defined in its own composable function.

The [FioriObjectCellTestTags](-fiori-object-cell-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.
