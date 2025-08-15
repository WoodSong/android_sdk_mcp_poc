//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.datepicker.ui](index.md)/[rememberFioriDatePickerState](remember-fiori-date-picker-state.md)

# rememberFioriDatePickerState

[JVM]\

@Composable

fun [rememberFioriDatePickerState](remember-fiori-date-picker-state.md)(data: [FioriCalendarData](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) = FioriCalendarData()): [FioriDatePickerState](-fiori-date-picker-state/index.md)

Create and remember [FioriDatePickerState](-fiori-date-picker-state/index.md) for [DatePicker](-date-picker.md). This should be used when the values passed to [FioriCalendarData](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) are not expected to change. Note: Using this function does not recompose the [DatePicker](-date-picker.md) when any of the values in [FioriCalendarData](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) are changed. If changing the values and recomposition is required, use [FioriDatePickerState](-fiori-date-picker-state/index.md) directly.

#### Parameters

JVM

| | |
|---|---|
| data | [FioriCalendarData](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) object to configure the [DatePicker](-date-picker.md). |
