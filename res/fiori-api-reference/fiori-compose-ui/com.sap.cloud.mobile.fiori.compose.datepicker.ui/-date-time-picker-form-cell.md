//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.datepicker.ui](index.md)/[DateTimePickerFormCell](-date-time-picker-form-cell.md)

# DateTimePickerFormCell

[JVM]\

@Composable

fun [DateTimePickerFormCell](-date-time-picker-form-cell.md)(modifier: Modifier = Modifier, mode: DateTimePicker.DateTimePickerMode = DateTimePickerMode.DATE_PICKER, label: String, required: Boolean = false, helperText: String = &quot;&quot;, errorMessage: String = &quot;&quot;, dateValueFormatter: String = &quot;MMM d, y&quot;, timeValueFormatter: String = &quot;h:mm a&quot;, pickerFormatter: String = &quot;E, MMM d&quot;, rangeFormatter: String = &quot;MMM d&quot;, datePickerState: [FioriDatePickerState](-fiori-date-picker-state/index.md) = rememberFioriDatePickerState(), timePickerState: TimePickerState = rememberTimePickerState(), dateSupportText: String = stringResource(R.string.date_picker_support), rangeSupportText: String = stringResource(R.string.date_picker_range_support), timeSupportText: String = stringResource(R.string.time_picker_support), useDateInput: Boolean = false, useTimeInput: Boolean = false, initialTimeCleared: Boolean = true, isError: Boolean = false, enabled: Boolean = true, onDateClicked: (Date, [FioriDatePickerState](-fiori-date-picker-state/index.md), [FioriCalendarState](../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar-state/index.md)) -&gt; Unit? = null, onDateCleared: ([FioriDatePickerState](-fiori-date-picker-state/index.md)) -&gt; Unit? = null, onDateNegativeButtonClicked: ([FioriDatePickerState](-fiori-date-picker-state/index.md)) -&gt; Unit? = null, onDatePositiveButtonClicked: ([FioriDatePickerState](-fiori-date-picker-state/index.md)) -&gt; Unit? = null, onDateCancel: ([FioriDatePickerState](-fiori-date-picker-state/index.md)) -&gt; Unit? = null, onTimeNegativeButtonClicked: (TimePickerState) -&gt; Unit? = null, onTimePositiveButtonClicked: (TimePickerState) -&gt; Unit? = null, dateColors: [DatePickerColors](-date-picker-colors/index.md) = DatePickerDefaults.colors(), dateTextStyles: [DatePickerTextStyles](-date-picker-text-styles/index.md) = DatePickerDefaults.textStyles(), dateStyles: [DatePickerStyles](-date-picker-styles/index.md) = DatePickerDefaults.styles(), timeColors: [TimePickerColors](-time-picker-colors/index.md) = FioriTimePickerDefaults.colors(), timeTextStyles: [TimePickerTextStyles](-time-picker-text-styles/index.md) = FioriTimePickerDefaults.textStyles(), timeStyles: [TimePickerStyles](-time-picker-styles/index.md) = FioriTimePickerDefaults.styles())

The Fiori Date Time Picker Form Cell Composable function. It can be utilized to display a [DatePicker](-date-picker.md) or a TimePicker in a dialog.

The [DateTimePickerFormCellTestTags](-date-time-picker-form-cell-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | optional modifier |
| mode | the mode of the date time picker. The default is DateTimePickerMode.DATE_PICKER. |
| label | the label text of the form cell. |
| required | indicates whether the field is required. |
| helperText | the helper text displayed at the bottom of the form cell. |
| errorMessage | the error message displayed at the bottom of the form cell when there is an error. It will replace the helper text if both are provided. |
| dateValueFormatter | the formatter used to format the date value. The default is &quot;MMM d, y&quot;. |
| timeValueFormatter | the formatter used to format the time value. The default is &quot;h:mm a&quot;. |
| pickerFormatter | the formatter used to format the date in the date picker. The default is &quot;E, MMM d&quot;. |
| rangeFormatter | the formatter used to format the date in the date range picker. The default is &quot;MMM d&quot;. |
| datePickerState | the [FioriDatePickerState](-fiori-date-picker-state/index.md) to configure the behavior of the date picker. |
| timePickerState | the TimePickerState to configure the behavior of the time picker. |
| dateSupportText | the text displayed at the top of the date picker. |
| rangeSupportText | the text displayed at the top of the date picker when a range is selected. |
| timeSupportText | the text displayed at the top of the time picker. |
| useDateInput | a boolean indicating if the date picker should use an input field for date selection. |
| useTimeInput | a boolean indicating if the time picker should use an input field for time selection. |
| initialTimeCleared | a boolean indicating if the time picker should have no time selected initially. |
| isError | a boolean indicating if the form cell is in an error state. |
| enabled | a boolean indicating if the form cell is enabled. |
| onDateClicked | callback invoked when a date is clicked in the date picker. |
| onDateCleared | callback invoked when the date is cleared in the date picker. |
| onDateNegativeButtonClicked | callback invoked when the negative button is clicked in the date picker. |
| onDatePositiveButtonClicked | callback invoked when the positive button is clicked in the date picker. |
| onDateCancel | callback invoked when the date picker dialog is canceled. |
| onTimeNegativeButtonClicked | callback invoked when the negative button is clicked in the time picker. |
| onTimePositiveButtonClicked | callback invoked when the positive button is clicked in the time picker. |
| dateColors | optional [DatePickerColors](-date-picker-colors/index.md) object to customize the colors of the date picker. |
| dateTextStyles | optional [DatePickerTextStyles](-date-picker-text-styles/index.md) object to customize the text styles of the date picker. |
| dateStyles | optional [DatePickerStyles](-date-picker-styles/index.md) object to customize the styles of the date picker. |
| timeColors | optional [TimePickerColors](-time-picker-colors/index.md) object to customize the colors of the time picker. |
| timeTextStyles | optional [TimePickerTextStyles](-time-picker-text-styles/index.md) object to customize the text styles of the time picker. |
| timeStyles | optional [TimePickerStyles](-time-picker-styles/index.md) object to customize the styles of the time picker. |
