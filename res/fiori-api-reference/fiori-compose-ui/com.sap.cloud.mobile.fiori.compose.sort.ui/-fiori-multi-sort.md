//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.ui](index.md)/[FioriMultiSort](-fiori-multi-sort.md)

# FioriMultiSort

[JVM]\

@Composable

fun [FioriMultiSort](-fiori-multi-sort.md)(modifier: Modifier = Modifier, value: [FioriMultiSortValue](-fiori-multi-sort-value/index.md), onValueChange: ([FioriMultiSortValue](-fiori-multi-sort-value/index.md)) -&gt; Unit, enabled: Boolean = true, label: String = &quot;&quot;, helperText: String? = null, isError: Boolean = false, errorMessage: String? = null, useMeasuredSortCriteriaHeight: Boolean = true, colors: [FioriMultiSortColors](-fiori-multi-sort-colors/index.md) = FioriMultiSortDefaults.colors(), textStyles: [FioriMultiSortTextStyles](-fiori-multi-sort-text-styles/index.md) = FioriMultiSortDefaults.textStyles(), styles: [FioriMultiSortStyles](-fiori-multi-sort-styles/index.md) = FioriMultiSortDefaults.styles())

The composable FioriMultiSort component.

The [FioriMultiSortTestTags](-fiori-multi-sort-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | a Modifier object that defines the height/width of the [FioriMultiSort](-fiori-multi-sort.md). |
| value | a [FioriMultiSortValue](-fiori-multi-sort-value/index.md) represents the sort criteria. |
| onValueChange | lambda in which value was updated. |
| enabled | controls the enabled state of the [FioriMultiSort](-fiori-multi-sort.md). |
| label | label of the [FioriMultiSort](-fiori-multi-sort.md) |
| helperText | helper text of the [FioriMultiSort](-fiori-multi-sort.md) |
| isError | whether or not component has error. Default value was false |
| errorMessage | error message was presenting when 'isError' was true |
| useMeasuredSortCriteriaHeight | whether to use the measured fixed height for inner LazyColumn which presents all passed-in sort criteria. Each sort criterion will be presented in each row which has height declared with 'criterionRowHeight' in [FioriMultiSortDefaults.styles](-fiori-multi-sort-defaults/styles.md). By default, it was true. But, the [FioriMultiSort](-fiori-multi-sort.md) can NOT be used in the LazyColumn as a child if it was false. But, if you don't use [FioriMultiSort](-fiori-multi-sort.md) in LazyColumn and you have very small height space to present it, you can set it as false to let the sort criteria block scrollable. |
| colors | [FioriMultiSortColors](-fiori-multi-sort-colors/index.md) that will be used to determine the color of the [FioriMultiSort](-fiori-multi-sort.md) parts in different state. See [FioriMultiSortDefaults.colors](-fiori-multi-sort-defaults/colors.md) to customize |
| textStyles | [FioriMultiSortTextStyles](-fiori-multi-sort-text-styles/index.md) that will be used to determine the text style of the [FioriMultiSort](-fiori-multi-sort.md) parts in different state. See [FioriMultiSortDefaults.textStyles](-fiori-multi-sort-defaults/text-styles.md) to customize |
| styles | [FioriMultiSortStyles](-fiori-multi-sort-styles/index.md) that will be used to determine the style of the [FioriMultiSort](-fiori-multi-sort.md) parts in different state. E,g, the padding, height. See [FioriMultiSortDefaults.styles](-fiori-multi-sort-defaults/styles.md) to customize |
