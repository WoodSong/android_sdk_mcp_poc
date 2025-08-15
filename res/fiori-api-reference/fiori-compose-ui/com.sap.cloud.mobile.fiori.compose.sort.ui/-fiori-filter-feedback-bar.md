//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.ui](index.md)/[FioriFilterFeedbackBar](-fiori-filter-feedback-bar.md)

# FioriFilterFeedbackBar

[JVM]\

@Composable

fun [FioriFilterFeedbackBar](-fiori-filter-feedback-bar.md)(modifier: Modifier = Modifier, value: [FioriFilterChipValue](../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-filter-chip-value/index.md), onApply: ([FioriSortFilterCriteria](../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-sort-filter-criteria/index.md)) -&gt; Unit, enableFilterCounterChip: Boolean = true, filterCountChipOnClick: () -&gt; Unit = {}, singleRow: Boolean, enabled: Boolean = true, colors: [FioriFilterBarColors](-fiori-filter-bar-colors/index.md) = FioriFilterBarDefaults.colors(), textStyles: [FioriFilterBarTextStyles](-fiori-filter-bar-text-styles/index.md) = FioriFilterBarDefaults.textStyles(), styles: [FioriFilterBarStyles](-fiori-filter-bar-styles/index.md) = FioriFilterBarDefaults.styles())

Fiori Filter Bar.

The [FioriFilterBarTestTags](-fiori-filter-bar-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriFilterFeedbackBar](-fiori-filter-feedback-bar.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | The option modifier for the filter bar cell |
| value | The data to generate the FioriFilterBar UI |
| onApply | The call when user click the apply button for each filter/sort |
| enableFilterCounterChip | The boolean to enable the Filter Counter Chip,This chip have a number and text to display how many filter types be selected. |
| filterCountChipOnClick | The lambda be called when user click the Filter Counter Chip |
| singleRow | Does all the chips displayed in one row |
| enabled | Enable the chips or not |
| colors | The colors defined in FioriFilterBar, it have default value, user can also customize it |
| textStyles | The textStyles defined in FioriFilterBar, it have default value, user can also customize it |
| styles | The styles including padding size defined in FioriFilterBar, it have default value, user can also customize it |
