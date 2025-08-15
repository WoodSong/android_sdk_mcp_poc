//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.sort.ui](index.md)/[FioriSortFilterDialog](-fiori-sort-filter-dialog.md)

# FioriSortFilterDialog

[JVM]\

@Composable

fun [FioriSortFilterDialog](-fiori-sort-filter-dialog.md)(title: String, modifier: Modifier = Modifier, subtitleFormat: String = &quot;%1&quot;, applyButtonFormat: String = &quot;Show %1&quot;, unitSingular: String = &quot;Result&quot;, unitPlural: String = &quot;Results&quot;, resetButtonTitle: String = &quot;Reset&quot;, closeButtonContentDescription: String = &quot;Close&quot;, state: [FioriSortFilterDialogUiState](../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-sort-filter-dialog-ui-state/index.md) = rememberFioriSortFilterDialogUiState(), onDismiss: () -&gt; Unit = {}, onApply: ([FioriSortFilterCriteria](../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-sort-filter-criteria/index.md)) -&gt; Unit = {}, onDraftChange: ([FioriSortFilterCriteria](../com.sap.cloud.mobile.fiori.compose.sort.model/-fiori-sort-filter-criteria/index.md)) -&gt; Unit = {}, discardConfirmationData: [DiscardConfirmationData](../com.sap.cloud.mobile.fiori.compose.sort.model/-discard-confirmation-data/index.md)? = DiscardConfirmationData(
        title = stringResource(id = R.string.sort_filter_discard_title),
        message = stringResource(id = R.string.sort_filter_discard_message),
        positiveButtonText = stringResource(id = R.string.sort_filter_discard_positive_button),
        negativeButtonText = stringResource(id = R.string.sort_filter_discard_negative_button)
    ))

Fiori Sort and Filter Dialog

The [FioriSortFilterDialogTestTags](-fiori-sort-filter-dialog-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriSortFilterDialog](-fiori-sort-filter-dialog.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| title | The title of the dialog. |
| modifier | The Modifier to be applied to this dialog. |
| subtitleFormat | A format string used to construct the subtitle. Use &quot;%1$s&quot; for the item unit, &quot;%2$d&quot; for the number of filtered results, and &quot;%3$d&quot; for total result number. The default is &quot;%1$s %2$d of %3$d&quot;, which constructs a subtitle like: &quot;Results 10 of 20&quot;. |
| applyButtonFormat | A format string used to construct the title for the apply button. Use &quot;%1$d&quot; for the number of filtered results, and &quot;%2$s&quot; for the item unit. The default is &quot;Show %1$d %2$s&quot;, which constructs a title for the apply button like: &quot;Show 10 Results&quot;. |
| unitSingular | The item unit in singular format. The default is &quot;Result&quot;. |
| unitPlural | The item unit in plural format. The default is &quot;Results&quot;. |
| resetButtonTitle | The title for the reset button. The default is &quot;Reset&quot;. |
| closeButtonContentDescription | The content description for the close icon button. The default is &quot;Close&quot;. |
| state | A state holder for this dialog. Use [rememberFioriSortFilterDialogUiState](../com.sap.cloud.mobile.fiori.compose.sort.model/remember-fiori-sort-filter-dialog-ui-state.md) to create the state instance. |
| onDismiss | Executes when the user tries to dismiss the dialog. |
| onApply | Executes when the user tries to apply the sort and filter. |
| onDraftChange | Executes when the user tries to change the draft sort and filter criteria on the dialog. |
| discardConfirmationData | The data for the discard confirmation dialog. Pass null to disable the discard confirmation dialog. |

#### Throws

| | |
|---|---|
| IllegalArgumentException | Thrown when subtitleFormat or applyButtonFormat does not follow the format requirement, such as missing the placeholder &quot;%1$d&quot;. |
