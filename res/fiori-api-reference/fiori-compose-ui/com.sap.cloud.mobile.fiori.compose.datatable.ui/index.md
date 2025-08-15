//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.datatable.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [FioriDataTableColors](-fiori-data-table-colors/index.md) | [JVM]<br>interface [FioriDataTableColors](-fiori-data-table-colors/index.md) |
| [FioriDataTableDefaults](-fiori-data-table-defaults/index.md) | [JVM]<br>object [FioriDataTableDefaults](-fiori-data-table-defaults/index.md) |
| [FioriDataTableStyles](-fiori-data-table-styles/index.md) | [JVM]<br>interface [FioriDataTableStyles](-fiori-data-table-styles/index.md) |
| [FioriDataTableTestTags](-fiori-data-table-test-tags/index.md) | [JVM]<br>class [FioriDataTableTestTags](-fiori-data-table-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for a [FioriDataTable](-fiori-data-table.md). |
| [FioriDataTableTestTagsManager](-fiori-data-table-test-tags-manager/index.md) | [JVM]<br>class [FioriDataTableTestTagsManager](-fiori-data-table-test-tags-manager/index.md)(val tags: [FioriDataTableTestTags](-fiori-data-table-test-tags/index.md) = FioriDataTableTestTags.Builder().build())<br>Manages the test tags for the [FioriDataTable](-fiori-data-table.md). |
| [FioriDataTableTypography](-fiori-data-table-typography/index.md) | [JVM]<br>interface [FioriDataTableTypography](-fiori-data-table-typography/index.md) |
| [FioriDataTableUiState](-fiori-data-table-ui-state/index.md) | [JVM]<br>class [FioriDataTableUiState](-fiori-data-table-ui-state/index.md)(val data: [FioriDataTableData](../com.sap.cloud.mobile.fiori.compose.datatable.model/-fiori-data-table-data/index.md)) |

## Functions

| Name | Summary |
|---|---|
| [DataTableCounterInCard](-data-table-counter-in-card.md) | [JVM]<br>@Composable<br>fun [DataTableCounterInCard](-data-table-counter-in-card.md)(text: String, colors: [FioriDataTableColors](-fiori-data-table-colors/index.md) = FioriDataTableDefaults.colors(), typography: [FioriDataTableTypography](-fiori-data-table-typography/index.md) = FioriDataTableDefaults.typography(), styles: [FioriDataTableStyles](-fiori-data-table-styles/index.md) = FioriDataTableDefaults.styles()) |
| [DataTableInCard](-data-table-in-card.md) | [JVM]<br>@Composable<br>fun [DataTableInCard](-data-table-in-card.md)(data: [FioriDataTableData](../com.sap.cloud.mobile.fiori.compose.datatable.model/-fiori-data-table-data/index.md), colors: [FioriDataTableColors](-fiori-data-table-colors/index.md) = FioriDataTableDefaults.colors(), typography: [FioriDataTableTypography](-fiori-data-table-typography/index.md) = FioriDataTableDefaults.typography(), styles: [FioriDataTableStyles](-fiori-data-table-styles/index.md) = FioriDataTableDefaults.styles())<br>The [FioriDataTableTestTags](-fiori-data-table-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices. |
| [DataTableItem](-data-table-item.md) | [JVM]<br>@Composable<br>fun [DataTableItem](-data-table-item.md)(data: [FioriDataTableItemData](../com.sap.cloud.mobile.fiori.compose.datatable.model/-fiori-data-table-item-data/index.md), colors: [FioriDataTableColors](-fiori-data-table-colors/index.md) = FioriDataTableDefaults.colors(), typography: [FioriDataTableTypography](-fiori-data-table-typography/index.md) = FioriDataTableDefaults.typography(), styles: [FioriDataTableStyles](-fiori-data-table-styles/index.md) = FioriDataTableDefaults.styles())<br>The [FioriDataTableTestTags](-fiori-data-table-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices. |
| [DataTableItemIcon](-data-table-item-icon.md) | [JVM]<br>@Composable<br>fun [DataTableItemIcon](-data-table-item-icon.md)(data: [FioriDataTableItemData](../com.sap.cloud.mobile.fiori.compose.datatable.model/-fiori-data-table-item-data/index.md), color: Color, styles: [FioriDataTableStyles](-fiori-data-table-styles/index.md) = FioriDataTableDefaults.styles())<br>The [FioriDataTableTestTags](-fiori-data-table-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices. |
| [FioriDataTable](-fiori-data-table.md) | [JVM]<br>@Composable<br>fun [FioriDataTable](-fiori-data-table.md)(data: [FioriDataTableData](../com.sap.cloud.mobile.fiori.compose.datatable.model/-fiori-data-table-data/index.md), colors: [FioriDataTableColors](-fiori-data-table-colors/index.md) = FioriDataTableDefaults.colors(), typography: [FioriDataTableTypography](-fiori-data-table-typography/index.md) = FioriDataTableDefaults.typography(), styles: [FioriDataTableStyles](-fiori-data-table-styles/index.md) = FioriDataTableDefaults.styles(), modifier: Modifier = Modifier)<br>The composable Data Table component. |
| [rememberFioriDataTableCardUiState](remember-fiori-data-table-card-ui-state.md) | [JVM]<br>@Composable<br>fun [rememberFioriDataTableCardUiState](remember-fiori-data-table-card-ui-state.md)(data: [FioriDataTableData](../com.sap.cloud.mobile.fiori.compose.datatable.model/-fiori-data-table-data/index.md)): [FioriDataTableUiState](-fiori-data-table-ui-state/index.md) |

## Properties

| Name | Summary |
|---|---|
| [LocalFioriDataTableTestTagsManager](-local-fiori-data-table-test-tags-manager.md) | [JVM]<br>val [LocalFioriDataTableTestTagsManager](-local-fiori-data-table-test-tags-manager.md): ProvidableCompositionLocal&lt;[FioriDataTableTestTagsManager](-fiori-data-table-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [FioriDataTableTestTagsManager](-fiori-data-table-test-tags-manager/index.md). |
