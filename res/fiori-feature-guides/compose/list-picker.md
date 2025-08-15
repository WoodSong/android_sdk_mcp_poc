# List Picker

Applications often present a long list of items and allow users to express their choice in either single or multiple selections.

`List Picker` is designed to handle such a complex list with ease and allows developers to:

* Set custom views to present the target items.
* Bind items by their position.
* Track user interactions and selections and notify the application of the changes using callbacks.

The `List Picker` is displayed in a `Bottom Sheet` when viewed on a phone and in an `Alert Dialog` when viewed on a tablet.

`List Picker` on phone:

![List Picker Phone](images/list-picker-phone.png)

`List Picker` on tablet:

![List Picker Tablet](images/list-picker-tablet.png)

It can be configured to allow:

* Single selection: Presents the list of items with radio buttons and allows only one selection.

![List Picker Single Selection](images/list-picker-single-selection.png)

* Multi selection: Presents the list of items with check boxes and allows users to make multiple selections.

![List Picker Multi Selection](images/list-picker-multi-selection.png)

## API

The `ListPicker` `Composable` is the main entry point for displaying the list. Its API is as follows:

```kotlin
@Composable
fun ListPicker(
    items: @RawValue List<ListPickerItem>,
    data: ListPickerData,
    modifier: Modifier = Modifier,
    onSelectionUpdated: ((Set<Int>) -> Unit)? = null,
    colors: ListPickerColors = ListPickerDefaults.colors(),
    textStyles: ListPickerTextStyles = ListPickerDefaults.textStyles()
)
```

The three main parameters of the `ListPicker` `Composable` are the `ListPickerItem` `items`, the `ListPickerData` `data` and the `onSelectionUpdated` `Lambda`, of which the first two are required parameters. They are described in more detail below:

The `ListPickerItem` `Data Class` is used to define the items in the list. It accepts any `Composable` which is then displayed as the list item.

```kotlin
data class ListPickerItem(
    val item: @RawValue @Composable () -> Unit,
    val contentDescription: CharSequence,
    val id: Int = Int.MIN_VALUE
)
```

The `ListPickerData` `Data Class` defines the behavior of the `List Picker`. It is used to set the `List Picker` properties, such as label, whether it is single-select or multi-select, the picker's title and more.

```kotlin
data class ListPickerData(
    val enabled: Boolean = true,
    val label: CharSequence? = null,
    val displayValue: CharSequence? = null,
    val hint: CharSequence? = null,
    val pickerTitle: CharSequence? = null,
    val isSingleSelect: Boolean = false,
    val showExpanded: Boolean = false,
    val showSelectorOnStart: Boolean = true,
    val autoSaveSelection: Boolean = false,
    val anchorButtonText: CharSequence? = null,
    val selectedItems: MutableSet<Int> = mutableSetOf(),
    val selectedSectionData: @RawValue SelectedSectionData = SelectedSectionData(),
    val exitDialogData: @RawValue ExitDialogData = ExitDialogData(),
    val footerData: @RawValue FooterData = FooterData(),
    val validationData: @RawValue ValidationData = ValidationData(),
    val searchData: @RawValue SearchData = SearchData()
)
```

The `onSelectionUpdated` parameter is a `Lambda` expression that returns a `Set` of the indices of the items selected by the user.

```kotlin
val onSelectionUpdatedLambda: (Set<Int>) -> Unit = { selectedList ->
    // Do something with the selectedList e.g. update the display value based on the selections
    updateDisplayValue(selectedList)
}
```

## Usage in an Application

A basic example of how to use the `List Picker` in an application is as follows:

```kotlin
// Function to create a list of Text items
fun stringListPickerItemList(count: Int): List<ListPickerItem> {
    val textList = mutableListOf<ListPickerItem>()

    for (i in 0 until count) {
        val textItem = "Item $i"
        textList.add(ListPickerItem(item = {
            Text(text = textItem,
                modifier = Modifier.clearAndSetSemantics { })
        }, contentDescription = textItem))
    }

    return textList
}

val listOfString = stringListPickerItemList(100)

// Value to be displayed for the selected items
var displayValue by rememberSaveable {
    mutableStateOf("")
}

// Lambda to update the display value when user selection changes
val onSelectionUpdated: (Set<Int>) -> Unit = { selectedList ->
    displayValue = formatDisplayValue(listOfString, selectedList)
}

// Function to format the display value
fun formatDisplayValue(dataList: List<Any>, selectedList: Set<Int>): String {
    var displayValue = ""

    if (selectedList.isEmpty()) {
        displayValue = ""
     } else {
        for ((index, value) in selectedList.withIndex()) {
            var item = dataList[value]

            displayValue = if (index == 0) {
                item.toString()
            } else {
                "$displayValue, $item"
            }
        }
    }
    return displayValue
}

// Actual List Picker Composable
@Composable
ListPicker(
    items = listOfString,
    data = ListPickerData(
        label = "Multi Selection List Picker",
        hint = "Select",
        pickerTitle = "Select Item",
        displayValue = displayValue
    ),
    onSelectionUpdated = onSelectionUpdated
)
```

## List Picker for String Items

The SDK also provides a convenience `ListPicker` `Composable` which can be used for `String` items. This API accepts a `List` of `String` instead of a `List` of `ListPickerItem`.

```kotlin
@Composable
fun ListPicker(
    stringItems: List<String>,
    data: ListPickerData,
    modifier: Modifier = Modifier,
    onSelectionUpdated: ((Set<Int>) -> Unit)? = null,
    colors: ListPickerColors = ListPickerDefaults.colors(),
    textStyles: ListPickerTextStyles = ListPickerDefaults.textStyles()
)
```

And this can then be used as follows:

```kotlin
// Function to create list of Strings
fun stringList(count: Int): List<String> {
    val stringList = mutableListOf<String>()

    for (i in 0 until count) {
        stringList.add("Item $i")
    }

    return stringList
}

val listOfString = stringList(100)

// Value to be displayed for the selected items
var displayValue by rememberSaveable {
    mutableStateOf("")
}

// Lambda to update the display value when user selection changes
val onSelectionUpdated: (Set<Int>) -> Unit = { selectedList ->
    displayValue = formatDisplayValue(listOfString, selectedList)
}

// Function to format the display value
fun formatDisplayValue(dataList: List<Any>, selectedList: Set<Int>): String {
    var displayValue = ""

    if (selectedList.isEmpty()) {
        displayValue = ""
     } else {
        for ((index, value) in selectedList.withIndex()) {
            var item = dataList[value]

            displayValue = if (index == 0) {
                item.toString()
            } else {
                "$displayValue, $item"
            }
        }
    }
    return displayValue
}

// Actual List Picker Composable
@Composable
ListPicker(
    stringItems = listOfString,
    data = ListPickerData(
        label = "Multi Selection List Picker",
        hint = "Select",
        pickerTitle = "Select Item",
        displayValue = displayValue
    ),
    onSelectionUpdated = onSelectionUpdated
)
```

## List Picker Validation

`List Picker` supports a validation icon and message that can be used to validate user input. This can be configured using the `ValidationData` `Data Class`. Default icons are provided as well, based on whether error is enabled or not.

```kotlin
data class ValidationData(
    val enabled: Boolean = false,
    val isError: Boolean = false,
    val message: CharSequence? = null,
    val icon: FioriIcon? = FioriIcon(
        resId = if (isError) {
            R.drawable.ic_sap_icon_hint
        } else {
            R.drawable.ic_sap_icon_accept
        }
    )
)
```

To show an error icon and message:

```kotlin
@Composable
ListPicker(
    stringItems = stringList,
    data = ListPickerData(
        label = "Validation List Picker",
        hint = "Select",
        pickerTitle = "Choose Item",
        isSingleSelect = true,
        validationData = ValidationData(
            enabled = true,
            isError = true,
            message = "Please select at least one option"
        )
    )
)
```

![List Picker Validation Error](images/list-picker-error.png)

To show a regular validation icon and message:

```kotlin
@Composable
ListPicker(
    stringItems = stringList,
    data = ListPickerData(
        label = "Validation List Picker",
        hint = "Select",
        pickerTitle = "Choose Item",
        isSingleSelect = true,
        validationData = ValidationData(
            enabled = true,
            isError = false,
            message = "Option selected"
        )
    )
)
```

![List Picker Validation](images/list-picker-validation.png)

## Expanded List Picker in Phone

By default, the `List Picker` is displayed in a half-expanded `Bottom Sheet` when viewed on a phone. This behavior can be changed to display it in a fully-expanded state. This can be achieved as follows:

```kotlin
@Composable
ListPicker(
    stringItems = stringList,
    data = ListPickerData(
        label = "Expanded List Picker",
        hint = "Select",
        pickerTitle = "Choose Item",
        showExpanded = true
    )
)
```

## Exit Dialog

When users make a selection and click on the **Close** button, an `Exit Dialog` is displayed, which confirms whether the user wants to save or discard their selection. This behavior is enabled by default. The dialog title, message, and button text are all customizable. Application developers can also choose to not show the `Exit Dialog`. All of this can be done using the `ExitDialogData` `Data Class`.

```kotlin
data class ExitDialogData(
    val showDialog: Boolean = true,
    val title: CharSequence? = null,
    val message: CharSequence? = null,
    val confirmButtonText: CharSequence? = null,
    val dismissButtonText: CharSequence? = null
)

@Composable
ListPicker(
    stringItems = stringList,
    data = ListPickerData(
        label = "Expanded List Picker",
        hint = "Select",
        pickerTitle = "Choose Item",
        exitDialogData = ExitDialogData(showDialog = false)
    )
)
```

![List Picker Exit Dialog](images/list-picker-exit-dialog.png)

## Auto Save Single Selection List Picker

In the case of single selection, the `List Picker` can be configured to save the selection and close the picker without the user having to click on the **Apply** button. When this is enabled, the footer can also optionally be hidden so that the **Apply** button is not displayed. This can be achieved as follows:

```kotlin
@Composable
ListPicker(
    stringItems = stringList,
    data = ListPickerData(
        label = "Expanded List Picker",
        hint = "Select",
        pickerTitle = "Choose Item",
        isSingleSelect = true,
        autoSaveSelection = true,
        footerData = FooterData(enabled = false)
    )
)
```

## Left to Right

The `List Picker` allows you to position the selector (checkbox or radio) button on either left(start) or right(end) of the item view. This can be done as follows:

```kotlin
@Composable
ListPicker(
    stringItems = stringList,
    data = ListPickerData(
        label = "Expanded List Picker",
        hint = "Select",
        pickerTitle = "Choose Item",
        showSelectorOnStart = false
    )
)
```

![List Picker Selector End](images/list-picker-selector-end.png)

## Searching the List Picker

The List Picker also supports search functionality that allows application users to search the list for specific items and select the ones that satisfy the search criteria. Application developers can enable this feature by setting the `enabled` property of the `SearchData` parameter of the `ListPickerData` class to `true`.

```kotlin
@Composable
ListPicker(
    stringItems = stringList,
    data = ListPickerData(
        label = "Search List Picker",
        hint = "Select",
        pickerTitle = "Select Item",
        searchData = SearchData(enabled = true)
    )
)
```

When using [List Picker for String Items](#list-picker-for-string-items), default search logic is provided within the SDK. For other item types, the search logic has to be implemented by the application developer using the `onQueryChange` property of the `SearchData` parameter of the `ListPickerData` class. The search query entered by the application user is passed on as a String and the search logic should filter out the items based on the query and return the list of `id`s of the matching items.

```kotlin
@Composable
ListPicker(
    stringItems = stringList,
    data = ListPickerData(
        searchData = SearchData(enabled = true, onQueryChange = { queryText ->
            // String text match. The ids of the items correspond to their indexes in the list.
            val space = Regex("\\s+")
            val query = queryText.lowercase().split(space).toSet()
            val filteredList = mutableListOf<Int>()
            for ((index, value) in stringList.withIndex()) {
                if (value.lowercase().split(space).containsAll(query)) {
                    filteredList.add(index)
                }
            }
            filteredList
        })
    )
)
```

## Resetting Selections

Users can revert their current selections to the last saved selections by clicking the **Reset** button. Application developers can configure this by setting the `enabled` property of the `ResetSelectionsData` parameter of the `ListPickerData` class to `true`.

```kotlin
@Composable
ListPicker(
    stringItems = stringList,
    data = ListPickerData(
        label = "Reset List Picker",
        hint = "Select",
        pickerTitle = "Select Item",
        resetSelectionsData = ResetSelectionsData(enabled = true)
    )
)
```

A default label is provided but application developers can change it using the `label` property of `ResetSelectionsData`.

## Sections in List Picker

Application developers can display sections inside the list picker. The `sections` parameter of the list picker accepts a list of `ListPickerSection` data class objects. Its `sectionHeader` parameter accepts a `Composable` which can be used to display the section's title and a button to perform action on the entire section. The items belonging to that section can be set through the `items` parameter. The section can be configured to be either single select or multi select using the `isSingleSelectSection` parameter.

```kotlin
val textListSection1 = stringListPickerItemList(stringSectionedList1)
val textListSection2 = stringListPickerItemList(stringSectionedList2)
val textListSection3 = stringListPickerItemList(stringSectionedList3)

val sectionsState = rememberListPickerState(
    ListPickerData(
        label = "Sectioned Multi Select List Picker",
        hint = "Select",
        pickerTitle = "Select Item",
        selectedSectionData = SelectedSectionData(showSelected = false)
    )
)

val section1 = ListPickerSection(
    sectionHeader = {
        ListPickerSectionHeader(
            state = sectionsState,
            headerLabel = "Section 1",
            showButton = true,
            buttonText = "Select Section",
            onClick = {
                listPickerSelectSection(state = sectionsState, sectionId = 0)
            }
        )
    },
    items = textListSection1
)

val section2 = ListPickerSection(
    sectionHeader = {
        ListPickerSectionHeader(
            state = sectionsState,
            headerLabel = "Section 2",
            showButton = true,
            buttonText = "Select Section",
            onClick = {
                listPickerSelectSection(state = sectionsState, sectionId = 1)
            }
        )
    },
    items = textListSection2
)

val section3 = ListPickerSection(
    sectionHeader = {
        ListPickerSectionHeader(
            state = sectionsState,
            headerLabel = "Section 3",
            showButton = false
        )
    },
    items = textListSection3,
    showDivider = false
)

val sectionsList = listOf(section1, section2, section3)

@Composable
ListPicker(
    sections = sectionsList,
    state = sectionsState
)
```

![List Picker Sections](images/list-picker-sections.png)

## Progress Indicator in List Picker

A circular progress indicator can be displayed while the items are loaded in the list picker. This can be done by setting the `showProgressIndicator` parameter to `true`. This can be used with the `onLastItemReached` callback which is invoked when the user has scrolled past the last item in the list to toggle the progress indicator's visibility.

```kotlin
var numberOfItems by rememberSaveable { mutableIntStateOf(20) }
val stringListProgressIndicator = remember { stringList(count = numberOfItems).toMutableStateList() }
var showProgressIndicator by rememberSaveable { mutableStateOf(false) }
val scope = rememberCoroutineScope()

@Composable
ListPicker(
    stringItems = stringListProgressIndicator,
    data = ListPickerData(
        label = "Progress Indicator List Picker",
        hint = "Select",
        pickerTitle = "Select Item",
        showProgressIndicator = showProgressIndicator
    ),
    onLastItemReached = {
        showProgressIndicator = true
        scope.launch {
            // Imitate fetching data
            delay(5000)
            stringListProgressIndicator.addAll(stringList(count = numberOfItems + 20))
            numberOfItems += 20
            showProgressIndicator = false
        }
    }
)
```

![List Picker Progress Indicator](images/list-picker-progress-indicator.png)

## Required Field

A list picker can be marked as a required field by setting the `isRequired` parameter to true. This will add an asterisk (*) at the end of the label to indicate that a value must be selected. Note that this does not validate whether a value has been chosen or not. `ValidationData` data class must be used to validate the requirement. For more information, refer to [List Picker Validation](#list-picker-validation).

```kotlin
@Composable
ListPicker(
    stringItems = stringList,
    data = ListPickerData(
        label = "Required List Picker",
        hint = "Select",
        pickerTitle = "Choose At Least One Item",
        isSingleSelect = true,
        isRequired = true
    )
)
```

## Inline AI Notice

The Inline AI Notice is shown when displaying generative content, such as suggestions for list picker selections. Create an instance of `InlineNoticeData` with the appropriate data and pass it as a parameter of `ListPickerData`. A lambda function for handling hyperlink `onClick` events must also be provided. See [`InlineNotice`](./inline-notice.md) for more details.

```kotlin
val inlineNoticeData = InlineNoticeData(showInlineNotice = true)
ListPicker(
  /* other parameters */
  data = ListPickerData(
    inlineNoticeData = InlineNoticeData(showInlineNotice = true)
  ),
  onHyperlinkClick = { /* Handle inline notice hyperlink click */}
)
```

![Inline AI Notice](../images/inline-notice-list-picker.png)
