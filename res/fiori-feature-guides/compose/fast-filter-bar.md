# Filter Feedback Bar

The filter feedback bar is an area containing interactive chips that provides users quick access to filter controls. The interactive chips in the filter feedback bar indicate which filters have been applied and what filters are available. Users can modify the filters directly by tapping on the chips.

## Anatomy

The filter feedback bar sits between the app bar and content area. The chips in the filter feedback bar are grouped into two types:

* Active Filters: Indicate the sort (if it is a non-default sort) and filters currently applied to the list. They are represented by chips in the selected state. The active filters are always on the left side of inactive filters, with sort (if applicable) at the very left.

* Inactive Filters (for fast filters): Available filter options that are not currently applied to the list. Only fast filters will be shown as inactive filters. They are represented by chips in the non-selected state.

![Filter Feedback bar Anatomy Mobile](images/filter-feedback-bar_anatomy.png)

## How to Create a Filter Feedback Bar

### Preparing the Filter Feedback Bar Data

The following example creates a mutable list, `FioriFilterChipData`, instance. Usually, the filter feedback bar's behavior is based on the **Sort and Filter** dialog. The following example's data 'uiState' comes from the **Sort and Filter** dialog.

```kotlin
val fastFilterChips: MutableList<FioriFilterChipData> = mutableListOf(
        FioriFilterChipData(
            0,
            "Sort by",
            sortCriteria = uiState.sortCellUiState, //uiState refer to the one created in sort and filter guide
            isSelected = uiState.sortCellUiState.isActive(),
            alwaysExist = true
        ),
        FioriFilterChipData(
            1,
            "Show Favorites",
            fastFilterList = listOf(uiState.filterCellUiStateList[3]),
            overrideText = {
                "Show Favorites:" + (it[0] as FioriSwitchFilterUiState).filterCriteria
            },
            isSelected = uiState.filterCellUiStateList[3].isActive(),
            alwaysExist = true
        ),
        FioriFilterChipData(
            2,
            "List Location",
            fastFilterList = listOf(uiState.filterCellUiStateList[1]),
            isSelected = uiState.filterCellUiStateList[1].isActive(),
            alwaysExist = true
        ),
        FioriFilterChipData(
            3,
            "Status",
            fastFilterList = listOf(uiState.filterCellUiStateList[0]),
            alwaysExist = false,
            isSelected = uiState.filterCellUiStateList[0].isActive()
        ),
        FioriFilterChipData(
            4,
            "Distance",
            fastFilterList = listOf(uiState.filterCellUiStateList[2]),
            alwaysExist = false,
            isSelected = uiState.filterCellUiStateList[2].isActive()
        ),
    )

```

### Create `FioriFilterChipValue`

`FioriFilterChipValue` is a class that accepts the mutable list `FioriFilterChipData` as parameter . It will be used by the filter feedback bar to manage the dialog content.
The following example creates a `FioriFilterChipValue` instance:

```kotlin
val data = FioriFilterChipValue(fastFilterChips)
```

### Display the Filter Feedback Bar

Use the `FioriFilterFeedbackBar` composable function to display the filter feedback bar. The function accepts several arguments to configure the dialog. Some of the important arguments are as follows:

*  `modifier`: The attribute that alters the characteristics of the filter feedback bar area.
*  `value`: The data used to create the `FioriFilterBar`.
*  `onApply`: The callback function that gets executed when the user clicks the **Apply** button for every filter or sort.
*  `enableFilterCounterChip`: A Boolean value that, when set to `true`, enables the filter counter chip. This chip displays a number and text indicating the total number of selected filter types.
*  `filterCountChipOnClick`:The function that is triggered when the user clicks on the Filter Counter Chip.
*  `singleRow`: Determines whether all the chips are displayed in one row or not.
*  `enabled`: Controls whether the chips are enabled or disabled.
*  `colors`: The color specifications used in `FioriFilterBar`. While it has a default value, users have the option to customize it.
*  `textStyles`: The text style attributes used in `FioriFilterBar`. It comes with a default value, but users can also customize it.
*  `styles`: These include the padding size styles defined in `FioriFilterBar`. Although it has a default value, users can customize it according to their preferences.

The following example demonstrates how to create a filter feedback bar. The example includes the logic for sort and filter when the **Apply** button is clicked. It also sets the `FioriSortFilterDialogUiState.appliedFilteredResultNum` property to update the filtered number of results after applying the sort and filter criteria. In most cases you don't need to change this property, since it is updated automatically when the **Sort and Filter** dialog is closed. However, if you change the sort and filter criteria outside the dialog, such as the `FioriFilterFeedbackBar`, then you will need to update this property manually.

```kotlin
val workOrderListViewModel: WorkOrderListViewModel = viewModel()
val workOrderListUiState = workOrderListViewModel.uiState.collectAsState()
FioriFilterFeedbackBar(
    value = data,
    singleRow = true,
    filterCountChipOnClick = {
        toggleExitDialogVisibility(true)
    },

    onApply = {
        workOrderListViewModel.sortAndFilter(it)
        // uiState refers to the FioriSortFilterDialogUiState created in sort and filter guide
        uiState.appliedFilteredResultNum = workOrderListUiState.value.dataList.size
    },
)
```

## Filter Counter Chip

When `enableFilterCounterChip` is enabled in `FioriFilterFeedbackBar`, a chip displaying the selected filter number will be shown. This chip is only displayed when the selected filter number is greater than 0.

![Filter Counter Chip](images/filter-feedback-bar-counter-chip.png)

## Applying Filters From the Filter Feedback Bar

In the **Sort and Filter** dialog, users can apply filters. All applied filters will be displayed in the feedback bar as active filters.

![Filter Feedback bar Anatomy Mobile](images/filter-feedback-bar-apply.gif)

## Removing Filters From the Filter Feedback Bar

If a filter chip in the Filter Feedback Bar has the `alwaysExist` property set to `false`, the filter chip will disappear when the filter is no longer active.

![Filter Feedback bar Anatomy Mobile](images/filter-feedback-bar-remove.gif)
