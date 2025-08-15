//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.datepicker.ui](index.md)/[DatePicker](-date-picker.md)

# DatePicker

[JVM]\

@Composable

fun [DatePicker](-date-picker.md)(modifier: Modifier = Modifier, state: [FioriDatePickerState](-fiori-date-picker-state/index.md) = rememberFioriDatePickerState(), pickerOpened: Boolean, updatePickerOpened: (Boolean) -&gt; Unit, updatePickedDateString: (String) -&gt; Unit? = null, updateDateCleared: (Boolean) -&gt; Unit? = null, supportText: String = stringResource(R.string.date_picker_support), rangeSupportText: String = stringResource(R.string.date_picker_range_support), pickerFormatter: String = &quot;E, MMM d&quot;, rangeFormatter: String = &quot;MMM d&quot;, useInput: Boolean = false, useRange: Boolean = false, onDateClicked: (Date, [FioriDatePickerState](-fiori-date-picker-state/index.md), [FioriCalendarState](../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar-state/index.md)) -&gt; Unit? = null, onDateCleared: ([FioriDatePickerState](-fiori-date-picker-state/index.md)) -&gt; Unit? = null, onNegativeButtonClicked: ([FioriDatePickerState](-fiori-date-picker-state/index.md)) -&gt; Unit? = null, onPositiveButtonClicked: ([FioriDatePickerState](-fiori-date-picker-state/index.md)) -&gt; Unit? = null, onCancel: ([FioriDatePickerState](-fiori-date-picker-state/index.md)) -&gt; Unit? = null, colors: [DatePickerColors](-date-picker-colors/index.md) = DatePickerDefaults.colors(), textStyles: [DatePickerTextStyles](-date-picker-text-styles/index.md) = DatePickerDefaults.textStyles(), styles: [DatePickerStyles](-date-picker-styles/index.md) = DatePickerDefaults.styles())

The Fiori Date Picker Composable function. It utilizes [FioriCalendar](../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md) alongside a header, footer buttons, and other related actions to allow the management of picking a date or a date range.

The [DatePickerTestTags](-date-picker-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | optional modifier |
| state | the [FioriDatePickerState](-fiori-date-picker-state/index.md) to configure the behavior of the date picker. |
| pickerOpened | a boolean indicating if the date picker is opened or not. |
| updatePickerOpened | callback invoked when the date picker is closed to update the picker opened state. |
| updatePickedDateString | callback invoked when the picked date is changed to update the string representing the picked date. |
| updateDateCleared | callback invoked when the clear button is pressed or when a date is selected to update the date cleared state. |
| supportText | the text displayed at the top of the date picker. |
| rangeSupportText | the text displayed at the top of the date picker when a range is selected. |
| pickerFormatter | the date format used to display the selected date. |
| rangeFormatter | the date format used to display the dates in the selected date range. |
| useInput | a boolean indicating if the date picker should use an input field for date selection. |
| useRange | a boolean indicating if the date picker should allow range selection. |
| onDateClicked | callback invoked when a date is clicked. |
| onDateCleared | callback invoked when the date is cleared. |
| onNegativeButtonClicked | callback invoked when the negative button is clicked. |
| onPositiveButtonClicked | callback invoked when the positive button is clicked. |
| onCancel | callback invoked when the cancel button is clicked. |
| colors | optional [DatePickerColors](-date-picker-colors/index.md) object to customize the colors of the date picker. |
| textStyles | optional [DatePickerTextStyles](-date-picker-text-styles/index.md) object to customize the text styles of the date picker. |
| styles | optional [DatePickerStyles](-date-picker-styles/index.md) object to customize the styles of the date picker. |
