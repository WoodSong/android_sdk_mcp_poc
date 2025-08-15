//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](index.md)/[rememberFioriListPickerFilterUiState](remember-fiori-list-picker-filter-ui-state.md)

# rememberFioriListPickerFilterUiState

[JVM]\

@Composable

fun [rememberFioriListPickerFilterUiState](remember-fiori-list-picker-filter-ui-state.md)(id: String, initialFilterCriteria: List&lt;Int&gt;, config: [FioriListPickerFilterConfig](-fiori-list-picker-filter-config/index.md) = FioriListPickerFilterConfig.Builder().build()): [FioriListPickerFilterUiState](-fiori-list-picker-filter-ui-state/index.md)

Creates and remembers a [FioriListPickerFilterUiState](-fiori-list-picker-filter-ui-state/index.md) across compositions.

#### Parameters

JVM

| | |
|---|---|
| id | A unique ID that identifies the filter criterion. |
| initialFilterCriteria | The initial filter criteria for the ListPicker Filter Cell. |
| config | The UI configuration of the ListPicker Form Cell. |
