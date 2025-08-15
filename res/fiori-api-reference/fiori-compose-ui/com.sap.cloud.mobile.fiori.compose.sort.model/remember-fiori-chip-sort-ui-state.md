//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.model](index.md)/[rememberFioriChipSortUiState](remember-fiori-chip-sort-ui-state.md)

# rememberFioriChipSortUiState

[JVM]\

@Composable

fun [rememberFioriChipSortUiState](remember-fiori-chip-sort-ui-state.md)(initialSortCriteria: List&lt;[ChipData](../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt;, config: [FioriChipSortConfig](-fiori-chip-sort-config/index.md) = FioriChipSortConfig.Builder().build(), defaultSortCriteria: List&lt;[ChipData](../com.sap.cloud.mobile.fiori.compose.chip.model/-chip-data/index.md)&gt; = initialSortCriteria): [FioriChipSortUiState](-fiori-chip-sort-ui-state/index.md)

Creates a [FioriChipSortUiState](-fiori-chip-sort-ui-state/index.md) that is remembered across compositions.

#### Parameters

JVM

| | |
|---|---|
| initialSortCriteria | Initial sort criteria for the Chip Sort Cell. |
| config | The UI configuration of the Chip Form Cell. |
| defaultSortCriteria | The default sort criteria when the sort is reset. |
