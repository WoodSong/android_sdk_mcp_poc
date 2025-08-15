# Sort and Filter

Sorting and filtering are two methods for refining results from a long list of items. These features aid users in navigating large amounts of data, making it easier to find specific information.

Typically, filter controls are displayed in a full-screen dialog on mobile devices or a modal dialog on tablet devices. Users can tap the "Reset" button to return to the full list of results in their default order.

## Anatomy

The sort and filter dialog is made up of reusable and modular sections. Each section consists of different types of controls or form cells.

- Top App Bar: The top app bar includes a dismiss icon button, a dialog title, a subtitle, and a "Reset" button. The dismiss icon button allows users to close the dialog without applying changes, while the "Reset" button restores all sort and filter settings to their original state. By default, the "Reset" action will return the full list of results in the default order. The subtitle shows the count of filtered items in relation to the total number of items, formatted as "\<item unit\> \<number of filtered items\> of \<number of all items\>". For example, "Results 10 of 22".
- Sort Section (Optional): If a sort feature is available, it appears as the first section in the dialog. The sort section includes a chip form cell, where users can select a single chip as the property by which to sort the data.
- Filter Section (Optional): The filter section provides several form cells, allowing users to set filtering criteria. These form cells can be of various types, including chip form cell, list picker form cell, slider form cell, and switch form cell.
- Persistent Footer: The persistent footer contains a primary button that applies the changes and closes the dialog. By default, the primary button has a label formatted as "Show \<number of filtered items\> \<item unit\>". For example, the label could be "Show 10 Results".

This is the sort and filter dialog on mobile devices:

![Sort and Filter Anatomy Mobile](images/sort-and-filter-anatomy-mobile.png)

This is the sort and filter dialog on tablet devices:

![Sort and Filter Anatomy Tablet](images/sort-and-filter-anatomy-tablet.png)

## Create State Holder for Dialog

### Create `FioriChipSortUiState`

A `FioriChipSortUiState` instance is used for configuring the sort section. Use `rememberFioriChipSortUiState` to create a `FioriChipSortUiState` instance. A list of `ChipData` is passed into the `initialSortCriteria` argument to define the available chips in the sort section. A `FioriChipSortConfig` instance is passed into the `config` argument to configure the style of the chip form cell.

The following example creates a `FioriChipSortUiState` instance. This instance adds six chips to the sort section, sets the "Priority" chip as initially selected, configures the chip form cell for multiple rows, and sets the sort section heading to "Sort By".

```kotlin
// The initial sort criteria
val sortCellUiState = rememberFioriChipSortUiState(
    initialSortCriteria = listOf(
        ChipData(0, "Priority", true),
        ChipData(1, "Description"),
        ChipData(2, "Due Date"),
        ChipData(3, "Order ID"),
        ChipData(4, "A-Z"),
        ChipData(5, "Z-A"),
    ),
    config = FioriChipSortConfig.Builder()
        .setSingleRow(false)
        .setLabel("Sort By")
        .build()
)
```

### Create `FioriChipFilterUiState`

A `FioriChipFilterUiState` instance is used to configure the chip form cell in the filter section. Use `rememberFioriChipFilterUiState` to create an instance of `FioriChipFilterUiState`. The `id` argument is used to identify the filter criterion. A list of `ChipData` is passed into the `initialFilterCriteria` argument to define the available chips in the chip form cell. A `FioriChipFilterConfig` instance is passed into the `config` argument to configure the style of the chip form cell.

The following example creates a `FioriChipFilterUiState` instance. This instance sets "Status" as the filter criterion identifier, adds six chips to the chip form cell, configures the chip form cell for multiple rows, enables multiple selection, and sets the chip form cell heading to "Status".

```kotlin
// The initial filter criteria for "Status" property. A chip form cell.
val statusFilterUiState = rememberFioriChipFilterUiState(
    id = "Status",
    initialFilterCriteria = listOf(
        ChipData(0, "Received"),
        ChipData(1, "Started"),
        ChipData(2, "Transfer"),
        ChipData(3, "Completed"),
        ChipData(4, "Pending Review"),
        ChipData(5, "Rejected"),
    ),
    config = FioriChipFilterConfig.Builder()
        .setLabel("Status")
        .setMultipleSelection(true)
        .setSingleRow(false)
        .build()
)
```

### Create `FioriListPickerFilterUiState`

A `FioriListPickerFilterUiState` instance is used for configuring the list picker form cell in the filter section. Use `rememberFioriListPickerFilterUiState` to create a `FioriListPickerFilterUiState` instance. The `id` argument is used to identify the filter criterion. A list of integers is passed into the `initialFilterCriteria` argument to define the initial selected items. A `FioriListPickerFilterConfig` instance is passed into the `config` argument to configure the style of the list picker form cell.

The following example creates a `FioriListPickerFilterUiState` instance. This instance sets "Location" as the filter criterion identifier, adds four items to the list picker, sets a hint as "Select Location", and sets the list picker form cell heading and picker dialog title to "Location".

```kotlin
// The initial filter criteria for "Location" property. A list picker form cell.
val listPickerItems = listOf(
    ListPickerItem(
        item = { Text("Warehouse 01") },
        contentDescription = "Warehouse 01",
        id = 0
    ),
    ListPickerItem(
        item = { Text("Warehouse 02") },
        contentDescription = "Warehouse 02",
        id = 1
    ),
    ListPickerItem(
        item = { Text("Warehouse 03") },
        contentDescription = "Warehouse 03",
        id = 2
    ),
    ListPickerItem(
        item = { Text("Warehouse 04") },
        contentDescription = "Warehouse 04",
        id = 3
    )
)
val locationFilterUiState = rememberFioriListPickerFilterUiState(
    id = "Location",
    initialFilterCriteria = listOf(),
    config = FioriListPickerFilterConfig.Builder()
        .setLabel("Location")
        .setHint("Select Location")
        .setPickerTitle("Location")
        .setListPickerItems(listPickerItems)
        .build()
)
```

When you create the list picker items, you must give each item a content description. The sort and filter dialog will use the content descriptions to construct the display value of the list picker after users have selected items:

![Sort and Filter List Picker Display Value](images/sort-and-filter-listpicker-displayvalue.png)

### Create `FioriSliderFilterUiState`

A `FioriSliderFilterUiState` instance is used for configuring the slider form cell in the filter section. Use `rememberFioriSliderFilterUiState` to create a `FioriSliderFilterUiState` instance. The `id` argument is used to identify the filter criterion. A `FioriSliderValue` instance is passed in to the `fiorisliderValue` argument to manage the value state of the slider. By default, an instance of `FioriSliderValue` is used, but you can create a subclass of `FioriSliderValue` to customize how the value is displayed. The `initialFilterCriteria` argument specifies the predefined initial value. The `defaultValue` argument specifies the default value after users reset the filters. A `FioriSliderFilterConfig` instance is passed in to the `config` argument to configure the style of the slider form cell.

The following example creates a `FioriSliderFilterUiState` instance. This instance sets "Estimated Distance" as the filter criterion identifier, uses a subclass of `FioriSliderValue` to display "miles" as the unit after the float value, sets initial and default values to 0.0, and sets the slider form cell heading to "Estimated Distance".

```kotlin
private class EstDistanceSliderFormCellValue(
    value: Float? = null,
    valueRange: ClosedFloatingPointRange<Float> = 0f..100f,
    decimalPlaces: Int = 0,
    valueRangeDecoration: ClosedRange<String>? = null
) : FioriSliderValue(
    value = value, valueRange = valueRange,
    decimalPlaces = decimalPlaces, valueRangeDecoration = valueRangeDecoration
) {

    override fun selectedValueDecoration(): String {
        return formatValue(sliderValue).plus(" miles")
    }

}

// The initial filter criteria for "Estimated Distance" property. A slider form cell.
val estDistanceUiState = rememberFioriSliderFilterUiState(
    id = "Estimated Distance",
    fioriSliderValue = EstDistanceSliderFormCellValue(),
    initialFilterCriteria = 0f,
    defaultValue = 0f,
    config = FioriSliderFilterConfig.Builder()
        .setSliderLabel("Estimated Distance")
        .build()
)
```

### Create `FioriSwitchFilterUiState`

A `FioriSwitchFilterUiState` instance is used for configuring the switch form cell in the filter section. Use `rememberFioriSwitchFilterUiState` to create a `FioriSwitchFilterUiState` instance. The `id` argument is used to identify the filter criterion. The `initialFilterCriteria` argument accepts a boolean value that defines the initial value in the switch. The `defaultValue` argument specifies the default value after users reset the filters. A `FioriSwitchFilterConfig` instance is passed into the `config` argument to configure the style of the switch form cell.

The following example creates a `FioriSwitchFilterUiState` instance. This instance sets "Show Favorites" as the filter criterion identifier, sets initial and default values to `false`, and sets the switch form cell heading to "Show Favorites".

```kotlin
// The initial filter criteria for "Show Favorites" property. A switch form cell.
val favoritesUiState = rememberFioriSwitchFilterUiState(
    id = "Show Favorites",
    initialFilterCriteria = false,
    defaultValue = false,
    config = FioriSwitchFilterConfig.Builder()
        .setLabel(
            ToggleLabel(
                checkedLabel = "Show Favorites",
                uncheckedLabel = "Show Favorites"
            )
        ).build()
)
```

### Create `FioriSortFilterDialogUiState`

The `FioriSortFilterDialogUiState` is a state holder class that combines all the sort and filter UI states that are mentioned above. It will be used by the sort and filter dialog to manage the state of the whole dialog content. Use `rememberFioriSortFilterDialogUiState` to create a `FioriSortFilterDialogUiState` instance. The `sortCellUiState` argument accepts a `FioriChipSortUiState` instance for managing the sort section. The `initialFilterResultNum` argument defines the predefined filter result number when opening the dialog. The `initialTotalResultNum` argument defines the predefined total result number when opening the dialog. The `filterCellUiStateList` argument accepts a list of `FioriFilterCellUiState` instances for managing the filter section. You can add the instances of `FioriChipFilterUiState`, `FioriListPickerFilterUiState`, `FioriSliderFilterUiState`, and `FioriSwitchFilterUiState` to the list.

The following example creates a `FioriSortFilterDialogUiState` instance. This instance creates a chip form cell in the sort section, sets the initial filtered result number to 10, sets the initial total result number to 22, and adds four form cells to the filter section.

```kotlin
// The variables sortCellUiState, statusFilterUiState, locationFilterUiState, estDistanceUiState, favoritesUiState are defined in previous examples.
// Construct and remember the dialog ui state.
val uiState = rememberFioriSortFilterDialogUiState(
    sortCellUiState = sortCellUiState,
    initialFilteredResultNum = 10,
    initialTotalResultNum = 22,
    filterCellUiStateList = listOf(
        statusFilterUiState,
        locationFilterUiState,
        estDistanceUiState,
        favoritesUiState
    )
)
```

## Display the Dialog

Use the `FioriSortFilterDialog` composable function to display the sort and filter dialog. The function accepts several arguments to configure the dialog. Some of the important arguments are as follows:

- `title`: The title of the dialog.
- `state`: A state holder for this dialog. Use `rememberFioriSortFilterDialogUiState` to create the state instance.
- `onDismiss`: Executes when users try to dismiss the dialog.
- `onApply`: Executes when users try to apply the sort and filter settings.
- `onDraftChange`: Executes when users try to change the draft sort and filter settings on the dialog.
- `discardConfirmationData`: The data for the discard confirmation dialog. Pass `null` to disable the discard confirmation dialog. When users tap the dismiss icon button, or tap outside of the dialog on a tablet, a discard confirmation alert is displayed. Users can tap the "Discard" button to discard the new filters, or tap the "Apply" button to apply the new filters.

The following example demonstrates how to add an icon button to the top app bar. When users tap this button, a sort and filter dialog is displayed. The example also includes the logic for closing the dialog when users either apply the sorting and filtering settings or dismiss the dialog.

```kotlin
val openDialog = rememberSaveable { mutableStateOf(false) }
if (openDialog.value) {
    FioriSortFilterDialog(
        title = "Sort and Filter",
        unitSingular = "Order", // Default is "Result"
        unitPlural = "Orders", // Default is "Results"
        state = uiState, // Refer to the above example for creating a 'uiState'.
        onDismiss = {
            openDialog.value = false // Close dialog
        },
        onApply = {
            // Apply the sorting and filtering settings...
            openDialog.value = false // Close dialog
        },
        onDraftChange = {
            // Handle draft change before applying the sorting and filtering settings...
        },
        discardConfirmationData = DiscardConfirmationData(
            title = "Changes not applied",
            message = "Do you want to discard the new filters you set?",
            positiveButtonText = "Apply",
            negativeButtonText = "Discard"
        )
    )
}

val toolbarState by createToolbarState()
val scaffoldState by rememberFioriToolbarScaffoldState(toolbarState)
FioriScaffold(
    modifier = Modifier.windowInsetsPadding(WindowInsets.safeDrawing),
    state = scaffoldState,
    scrollStrategy = FioriScrollStrategy.Fix,
    topBar = {
        FioriTopAppBar(
            toolbarState = scaffoldState.toolbarState,
            leadingAction = LeadingAction(
                symbol = ActionImage(FioriIcon(R.drawable.ic_sap_icon_arrow_left)),
                contentDescription = "Back"
            ) {
                // Navigate back...
             },
            content = FioriTopAppBarModel(
                title = "Work Orders"
            ),
            actions = listOf(
                TopAppBarAction(
                    symbol = ActionSymbol(ActionImage(FioriIcon(R.drawable.ic_sap_icon_filter_outlined))),
                    contentDescription = "Sort And Filter",
                    action = {
                        openDialog.value = true // Update the mutable state to open the sort and filter dialog.
                    }
                )
            )
        )
    }
) {
    // Display the object list after it is sorted and filtered...
}
```

![Sort and Filter Dialog](images/sort-and-filter-anatomy-tablet.png)

![Discard Confirmation Dialog](images/sort-and-filter-discard-confirmation.png)

## Apply the Sorting and Filtering Criteria

After users tap the "Show N Results" button, the `onApply` callback will be executed. The selected sort and filter criteria from the users are passed into the callback function as a `FioriSortFilterCriteria` instance. The `FioriSortFilterCriteria` class has the following properties:

- `sortBy`: The sort condition by which to sort the data.
- `filters`: A list of `FioriFilterCondition` objects that define the filters to be applied.

You can apply your own sorting and filtering logic in your code by using the `FioriSortFilterCriteria` instance.

The following example applies sorting and filtering to a list of `WorkOrder` entities.

In the UI composable function:

```kotlin
FioriSortFilterDialog(
    // ...
    onApply = { // it: FioriSortFilterCriteria
        workOrderListViewModel.sortAndFilter(it)
        openDialog.value = false
    }
)
```

In the `WorkOrderListViewModel` class:

```kotlin
@Immutable
data class WorkOrderListUiState(
    val dataList: List<WorkOrder> = emptyList()
)

// WorkOrder list UI state
private val _uiState = MutableStateFlow(WorkOrderListUiState())
val uiState: StateFlow<WorkOrderListUiState> = _uiState.asStateFlow()
// The full data set for WorkOrders
private lateinit var _allDataSet: List<WorkOrder>
// The filtered data set for WorkOrders
private lateinit var _filteredDataSet: List<WorkOrder>

fun sortAndFilter(criteria: FioriSortFilterCriteria) {
    // Get sort condition
    val sortCondition = criteria.sortBy
    // Get filters
    val filters = criteria.filters

    // Apply filtering
    val tempDataSet = _allDataSet.filter {
        match(it, filters)
    }
    if (sortCondition != null) {
        // Apply sorting
        when (sortCondition.text) {
            "Priority" -> {
                _filteredDataSet = tempDataSet.sortedBy { it.priority }
            }
            "Description", "A-Z" -> {
                _filteredDataSet = tempDataSet.sortedBy { it.description }
            }
            "Due Date" -> {
                _filteredDataSet = tempDataSet.sortedBy { it.dueDate }
            }
            "Order ID" -> {
                _filteredDataSet = tempDataSet.sortedBy { it.orderID }
            }
            "Z-A" -> {
                _filteredDataSet = tempDataSet.sortedByDescending { it.description }
            }
            else -> {
                _filteredDataSet = tempDataSet
            }
        }
    } else {
        _filteredDataSet = tempDataSet
    }
    // Update the data list on the UI
    _uiState.value = WorkOrderListUiState(
        dataList = _filteredDataSet
    )
}

/**
    * Get all the location items for ListPicker filtering.
    *
    * @return A map that contains location text as key and location id as value.
    */
fun allLocationItems(): Map<String, Int> {
    return mapOf(
        "Warehouse 01" to 0,
        "Warehouse 02" to 1,
        "Warehouse 03" to 2,
        "Warehouse 04" to 3,
    )
}

/**
 * Match a WorkOrder item by a list of filter conditions.
 */
private fun match(item: WorkOrder, filters: List<FioriFilterCondition<*>>): Boolean {
    var isMatch = true
    for (filter in filters) {
        when (filter.id) {
            "Status" -> {
                if (filter.values.isNotEmpty()) {
                    isMatch = isMatch && filter.stringValues.contains(item.status.text)
                }
            }
            "Location" -> {
                if (filter.intValues.isNotEmpty()) {
                    val locationId = allLocationItems()[item.location]
                    isMatch = isMatch && filter.intValues.contains(locationId)
                }
            }
            "Estimated Distance" -> {
                isMatch = isMatch && item.estimatedDistance >= filter.floatValues[0].toInt()
            }
            "Show Favorites" -> {
                if (filter.booleanValues[0]) {
                    isMatch = isMatch && item.isFavorite
                }
            }
        }
    }
    return isMatch
}
```

### Use of Generic Type in `FioriFilterCondition`

The `FioriFilterCondition` class uses a generic type for its `values` property. This is because the filter values can originate from different types of filter form cells:

- Chip form cell: Users can select one or multiple chips in the filter chip form cell. The labels of the selected chips are converted into a list of String values. You can use `FioriFilterCondition.stringValues` to get the selected list of Strings as a filter condition.
- List picker form cell: Users can select one or multiple list items in the list picker form cell. The IDs of the selected list items are converted into a list of Int values. You can use `FioriFilterCondition.intValues` to get the selected list of Int values as a filter condition.
- Slider form cell: The slider form cell has a float number on the slider. This float number is converted into a float list with only one element. You can use `FioriFilterCondition.floatValues[0]` to get the float number from the slider as a filter condition.
- Switch form cell: The switch form cell has a boolean value indicating its on or off status. This boolean is converted into a boolean list with only one element. You can use `FioriFilterCondition.booleanValues[0]` to get the boolean value of the switch as a filter condition.

## Handle Draft Change

If you want to handle the draft change logic, you can implement the `onDraftChange` callback. The `onDraftChange` callback is executed when users change the draft sort and filter criteria on the dialog, but these changes have not been applied via the "Show N Results" button yet. The user-selected sort and filter criteria are passed into the callback function as a `FioriSortFilterCriteria` instance.

The following example implements the `onDraftChange` callback function, which updates the number of filtered results in the sort and filter dialog.

In the UI composable function:

```kotlin
FioriSortFilterDialog(
    // ...
    onDraftChange = { // it: FioriSortFilterCriteria
        uiState.filteredResultNum = workOrderListViewModel.calculateDraftFilteredNum(it)
    }
)
```

In the `WorkOrderListViewModel` class:

```kotlin
fun calculateDraftFilteredNum(criteria: FioriSortFilterCriteria): Int {
    val filters = criteria.filters

    val tempDataSet = _allDataSet.filter {
        match(it, filters)
    }
    return tempDataSet.size
}

private fun match(item: WorkOrder, filters: List<FioriFilterCondition<*>>): Boolean {
    // Refer to the above example.
}
```

## Customize Subtitle and Apply Button Formats

Use the `subtitleFormat` argument to customize the subtitle format. It accepts a format string, where `%1$s` refers to the item unit, `%2$d` refers to the number of filtered results, and `%3$d` refers to the total number of results. The default is "%1$s %2$d of %3$d", which constructs a subtitle such as: "Results 10 of 20".

Use the `applyButtonFormat` argument to customize the apply button format. It accepts a format string, where `%1$d` refers to the number of filtered results, and `%2$s` refers to the item unit. The default is "Show %1$d %2$s", which constructs a title for the apply button such as: "Show 10 Results".

## API Reference

See [`FioriSortFilterDialog`](../../../../../reference/android/kdoc/fiori-compose-ui/fiori-compose-ui/com.sap.cloud.mobile.fiori.compose.sort.ui/-fiori-sort-filter-dialog.html)
