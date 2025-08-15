//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.datepicker.ui](../index.md)/[FioriDatePickerState](index.md)

# FioriDatePickerState

class [FioriDatePickerState](index.md)(val data: [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) = FioriCalendarData())

State for [DatePicker](../-date-picker.md). This should be used when the values passed to [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) are expected to change and the [DatePicker](../-date-picker.md) is required to be recomposed. If the values passed to [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) are not expected to be changed, use [rememberFioriDatePickerState](../remember-fiori-date-picker-state.md) instead.

#### Parameters

JVM

| | |
|---|---|
| data | [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) object to configure the [DatePicker](../-date-picker.md). |

## Constructors

| | |
|---|---|
| [FioriDatePickerState](-fiori-date-picker-state.md) | [JVM]<br>constructor(data: [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) = FioriCalendarData()) |

## Types

| Name | Summary |
|---|---|
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [data](data.md) | [JVM]<br>val [data](data.md): [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) |
| [pickedDate](picked-date.md) | [JVM]<br>lateinit var [pickedDate](picked-date.md): MutableState&lt;Date&gt; |
| [pickedDateCleared](picked-date-cleared.md) | [JVM]<br>lateinit var [pickedDateCleared](picked-date-cleared.md): MutableState&lt;Boolean&gt; |
| [pickedRange](picked-range.md) | [JVM]<br>lateinit var [pickedRange](picked-range.md): MutableState&lt;ArrayList&lt;Date&gt;&gt; |
| [pickedRangeEndDate](picked-range-end-date.md) | [JVM]<br>lateinit var [pickedRangeEndDate](picked-range-end-date.md): MutableState&lt;Date&gt; |
| [pickedRangeStartDate](picked-range-start-date.md) | [JVM]<br>lateinit var [pickedRangeStartDate](picked-range-start-date.md): MutableState&lt;Date&gt; |
| [rangePickOn](range-pick-on.md) | [JVM]<br>lateinit var [rangePickOn](range-pick-on.md): MutableState&lt;Boolean&gt;<br>Keeps track of which selection the range picker is on. True means the first selection has been made. False means the calendar isn't in range picker mode, or the second selection has been made, and the next click will count as the first selection for another range. |
| [selectedDate](selected-date.md) | [JVM]<br>lateinit var [selectedDate](selected-date.md): MutableState&lt;Date&gt;<br>The selected date. |
| [selectedDateCleared](selected-date-cleared.md) | [JVM]<br>lateinit var [selectedDateCleared](selected-date-cleared.md): MutableState&lt;Boolean&gt; |
| [selectedRange](selected-range.md) | [JVM]<br>lateinit var [selectedRange](selected-range.md): MutableState&lt;ArrayList&lt;Date&gt;&gt; |
| [selectedRangeEndDate](selected-range-end-date.md) | [JVM]<br>lateinit var [selectedRangeEndDate](selected-range-end-date.md): MutableState&lt;Date&gt; |
| [selectedRangeStartDate](selected-range-start-date.md) | [JVM]<br>lateinit var [selectedRangeStartDate](selected-range-start-date.md): MutableState&lt;Date&gt; |
