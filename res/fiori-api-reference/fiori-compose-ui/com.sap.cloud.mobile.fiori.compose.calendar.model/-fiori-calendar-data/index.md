//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.model](../index.md)/[FioriCalendarData](index.md)

# FioriCalendarData

data class [FioriCalendarData](index.md)(val enabled: Boolean = true, val locale: Locale = getCurrentLocale(), val viewType: [ViewType](../-view-type/index.md) = ViewType.WEEK, val initialExpandableViewType: [ViewType](../-view-type/index.md) = ViewType.WEEK, val startingDay: [StartingDay](../-starting-day/index.md) = StartingDay.SUNDAY, val startDate: Date = getDefaultStartEndDate(locale, true), val endDate: Date = getDefaultStartEndDate(locale, false), val initialVisibleDate: Date = getDayStart(Calendar.getInstance().time, getCurrentLocale()), val initialSelectedDate: Date = getDayStart(Calendar.getInstance().time, getCurrentLocale()), val showOutOfMonthDates: Boolean = true, val showMonthViewInLandscapeMode: Boolean = false, val isSelectionPersistent: Boolean = false, val showExpandableDragHandle: Boolean = true, val dateFormat: String = &quot;d&quot;, val dayFormat: Int = java.util.Calendar.NARROW_FORMAT, val headerData: [HeaderData](../-header-data/index.md) = HeaderData(), val primaryCalendar: [CalendarType](../-calendar-type/index.md) = CalendarType.GREGORIAN, val secondaryCalendar: [CalendarType](../-calendar-type/index.md) = CalendarType.OTHER, val primaryCalendarConversion: (Date) -&gt; String? = null, val secondaryCalendarConversion: (Date) -&gt; String? = null, val legendData: List&lt;[LegendData](../-legend-data/index.md)&gt; = ArrayList(), val specialDates: List&lt;Pair&lt;Date, Int&gt;&gt; = ArrayList(), val useRangeSelection: Boolean = false, val initialSelectedRangeStartDate: Date = getDayStart(Calendar.getInstance().time, getCurrentLocale()), val initialSelectedRangeEndDate: Date = getDayStart(Calendar.getInstance().time, getCurrentLocale()), val initialDateCleared: Boolean = true, val isDateDisabled: (Date) -&gt; Boolean? = null) : Parcelable

Data class to be used to configure the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md).

#### Parameters

JVM

| | |
|---|---|
| enabled | whether the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md) is enabled or not. The default value is true. |
| locale | the locale of the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md). By default, it uses the current locale of the device. |
| viewType | the [ViewType](../-view-type/index.md) of the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md). The default value is [ViewType.WEEK](../-view-type/-w-e-e-k/index.md). |
| initialExpandableViewType | the initial [ViewType](../-view-type/index.md), whether collapsed([ViewType.WEEK](../-view-type/-w-e-e-k/index.md)) or expanded([ViewType.MONTH](../-view-type/-m-o-n-t-h/index.md)) that will be used when [ViewType.EXPANDABLE](../-view-type/-e-x-p-a-n-d-a-b-l-e/index.md) is used as the [viewType](view-type.md). The default value is collapsed([ViewType.WEEK](../-view-type/-w-e-e-k/index.md)). Note: This only sets the expandable view type on initial launch of the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md). In order to change it later, use [fioriCalendarSwitchExpandableViewType](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/fiori-calendar-switch-expandable-view-type.md). |
| startingDay | the [StartingDay](../-starting-day/index.md) to be used as the first day of the week in the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md). |
| startDate | the starting Date of the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md). The week or month this date lies in will be the first week or month respectively in the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md). By default, the start date is 10 years from today's date. |
| endDate | the ending Date of the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md). The week or month this date lies in will be the last week or month respectively in the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md). By default, the end date is 10 years from today's date. |
| initialVisibleDate | the week or month this date belongs to will be visible to the user when the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md) is opened. The default date is today's date. Note: This only sets the visible date on initial launch of the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md).In order to change it later, use [fioriCalendarNavigateToDate](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/fiori-calendar-navigate-to-date.md). Also, the selected date may not lie in this week or month. In order to set the selected date as well, use the [initialSelectedDate](initial-selected-date.md) parameter on initialization or [fioriCalendarUpdateSelectedDate](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/fiori-calendar-update-selected-date.md) for later changes. |
| initialSelectedDate | the Date that should be initially selected. The default date is today's date. Note: This only sets the selected date on initial launch of the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md). In order to change it later, use [fioriCalendarUpdateSelectedDate](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/fiori-calendar-update-selected-date.md). |
| showOutOfMonthDates | whether dates not belonging to the visible month should be displayed or not. The default value is true. |
| showMonthViewInLandscapeMode | whether to show [ViewType.MONTH](../-view-type/-m-o-n-t-h/index.md) or expanded view when the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md) is being viewed on a phone in landscape mode. By default, the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md) only displays [ViewType.WEEK](../-view-type/-w-e-e-k/index.md) or collapsed view when in [ViewType.EXPANDABLE](../-view-type/-e-x-p-a-n-d-a-b-l-e/index.md) when a phone is in landscape mode even if it was in [ViewType.MONTH](../-view-type/-m-o-n-t-h/index.md) or expanded view in portrait mode. In order to show [ViewType.MONTH](../-view-type/-m-o-n-t-h/index.md) or expanded view in landscape mode, set this parameter to true. The default value is false. |
| isSelectionPersistent | whether the date selected should be persisted across week or month changes. When this is false, today's date is selected if the visible week or month is the current week or month respectively. For week view, the date in the visible week corresponding to the same day of the week as today is selected. For month view, the first day of the visible month is selected. The default values is false. |
| showExpandableDragHandle | whether to show the drag handle in [ViewType.EXPANDABLE](../-view-type/-e-x-p-a-n-d-a-b-l-e/index.md). The default values is true. |
| dateFormat | the format to be used to display the month and year in the header. |
| dayFormat | the format to be used to display the day labels. By default, on API 26(Android 8) and above, it displays the first letter of the day and below Android 8, it displays the first three letters. |
| headerData | the [HeaderData](../-header-data/index.md) object to configure the header options. |
| primaryCalendar | the primary [CalendarType](../-calendar-type/index.md) of the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md). The default value is [CalendarType.GREGORIAN](../-calendar-type/-g-r-e-g-o-r-i-a-n/index.md). |
| secondaryCalendar | the secondary [CalendarType](../-calendar-type/index.md) of the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md). The default value is [CalendarType.OTHER](../-calendar-type/-o-t-h-e-r/index.md). |
| primaryCalendarConversion | the function that is applied to each primary date in the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md) that takes the Date and converts it to another value to be displayed. This function is only applied when [primaryCalendar](primary-calendar.md) is [CalendarType.OTHER](../-calendar-type/-o-t-h-e-r/index.md). |
| secondaryCalendarConversion | the function that is applied to each secondary date in the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md) that takes the Date and converts it to another value to be displayed. This function is only applied when [secondaryCalendar](secondary-calendar.md) is [CalendarType.OTHER](../-calendar-type/-o-t-h-e-r/index.md). |
| legendData | the list of [LegendData](../-legend-data/index.md) objects to create status indicators and the legend group. |
| specialDates | the list of dates that should have a status indicator along with their corresponding index within [legendData](legend-data.md). |
| useRangeSelection | whether to use range selection or not. The default value is false. |
| initialSelectedRangeStartDate | the Date that should be initially selected as the start of the range if range selection is being used. The default date is today's date. |
| initialSelectedRangeEndDate | the Date that should be initially selected as the end of the range if range selection is being used. The default date is today's date. |
| initialDateCleared | whether the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md) should be initially cleared of any selected date. Note that this takes precedence over [initialSelectedDate](initial-selected-date.md). The default value is true. |
| isDateDisabled | the function that takes a Date and returns true if the date should be disabled. |

## Constructors

| | |
|---|---|
| [FioriCalendarData](-fiori-calendar-data.md) | [JVM]<br>constructor(enabled: Boolean = true, locale: Locale = getCurrentLocale(), viewType: [ViewType](../-view-type/index.md) = ViewType.WEEK, initialExpandableViewType: [ViewType](../-view-type/index.md) = ViewType.WEEK, startingDay: [StartingDay](../-starting-day/index.md) = StartingDay.SUNDAY, startDate: Date = getDefaultStartEndDate(locale, true), endDate: Date = getDefaultStartEndDate(locale, false), initialVisibleDate: Date = getDayStart(Calendar.getInstance().time, getCurrentLocale()), initialSelectedDate: Date = getDayStart(Calendar.getInstance().time, getCurrentLocale()), showOutOfMonthDates: Boolean = true, showMonthViewInLandscapeMode: Boolean = false, isSelectionPersistent: Boolean = false, showExpandableDragHandle: Boolean = true, dateFormat: String = &quot;d&quot;, dayFormat: Int = java.util.Calendar.NARROW_FORMAT, headerData: [HeaderData](../-header-data/index.md) = HeaderData(), primaryCalendar: [CalendarType](../-calendar-type/index.md) = CalendarType.GREGORIAN, secondaryCalendar: [CalendarType](../-calendar-type/index.md) = CalendarType.OTHER, primaryCalendarConversion: (Date) -&gt; String? = null, secondaryCalendarConversion: (Date) -&gt; String? = null, legendData: List&lt;[LegendData](../-legend-data/index.md)&gt; = ArrayList(), specialDates: List&lt;Pair&lt;Date, Int&gt;&gt; = ArrayList(), useRangeSelection: Boolean = false, initialSelectedRangeStartDate: Date = getDayStart(Calendar.getInstance().time, getCurrentLocale()), initialSelectedRangeEndDate: Date = getDayStart(Calendar.getInstance().time, getCurrentLocale()), initialDateCleared: Boolean = true, isDateDisabled: (Date) -&gt; Boolean? = null) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [dateFormat](date-format.md) | [JVM]<br>val [dateFormat](date-format.md): String |
| [dayFormat](day-format.md) | [JVM]<br>val [dayFormat](day-format.md): Int |
| [enabled](enabled.md) | [JVM]<br>val [enabled](enabled.md): Boolean = true |
| [endDate](end-date.md) | [JVM]<br>val [endDate](end-date.md): Date |
| [headerData](header-data.md) | [JVM]<br>val [headerData](header-data.md): [HeaderData](../-header-data/index.md) |
| [initialDateCleared](initial-date-cleared.md) | [JVM]<br>val [initialDateCleared](initial-date-cleared.md): Boolean = true |
| [initialExpandableViewType](initial-expandable-view-type.md) | [JVM]<br>val [initialExpandableViewType](initial-expandable-view-type.md): [ViewType](../-view-type/index.md) |
| [initialSelectedDate](initial-selected-date.md) | [JVM]<br>val [initialSelectedDate](initial-selected-date.md): Date |
| [initialSelectedRangeEndDate](initial-selected-range-end-date.md) | [JVM]<br>val [initialSelectedRangeEndDate](initial-selected-range-end-date.md): Date |
| [initialSelectedRangeStartDate](initial-selected-range-start-date.md) | [JVM]<br>val [initialSelectedRangeStartDate](initial-selected-range-start-date.md): Date |
| [initialVisibleDate](initial-visible-date.md) | [JVM]<br>val [initialVisibleDate](initial-visible-date.md): Date |
| [isDateDisabled](is-date-disabled.md) | [JVM]<br>val [isDateDisabled](is-date-disabled.md): (Date) -&gt; Boolean? = null |
| [isSelectionPersistent](is-selection-persistent.md) | [JVM]<br>val [isSelectionPersistent](is-selection-persistent.md): Boolean = false |
| [legendData](legend-data.md) | [JVM]<br>val [legendData](legend-data.md): List&lt;[LegendData](../-legend-data/index.md)&gt; |
| [locale](locale.md) | [JVM]<br>val [locale](locale.md): Locale |
| [primaryCalendar](primary-calendar.md) | [JVM]<br>val [primaryCalendar](primary-calendar.md): [CalendarType](../-calendar-type/index.md) |
| [primaryCalendarConversion](primary-calendar-conversion.md) | [JVM]<br>val [primaryCalendarConversion](primary-calendar-conversion.md): (Date) -&gt; String? = null |
| [secondaryCalendar](secondary-calendar.md) | [JVM]<br>val [secondaryCalendar](secondary-calendar.md): [CalendarType](../-calendar-type/index.md) |
| [secondaryCalendarConversion](secondary-calendar-conversion.md) | [JVM]<br>val [secondaryCalendarConversion](secondary-calendar-conversion.md): (Date) -&gt; String? = null |
| [showExpandableDragHandle](show-expandable-drag-handle.md) | [JVM]<br>val [showExpandableDragHandle](show-expandable-drag-handle.md): Boolean = true |
| [showMonthViewInLandscapeMode](show-month-view-in-landscape-mode.md) | [JVM]<br>val [showMonthViewInLandscapeMode](show-month-view-in-landscape-mode.md): Boolean = false |
| [showOutOfMonthDates](show-out-of-month-dates.md) | [JVM]<br>val [showOutOfMonthDates](show-out-of-month-dates.md): Boolean = true |
| [specialDates](special-dates.md) | [JVM]<br>val [specialDates](special-dates.md): List&lt;Pair&lt;Date, Int&gt;&gt; |
| [startDate](start-date.md) | [JVM]<br>val [startDate](start-date.md): Date |
| [startingDay](starting-day.md) | [JVM]<br>val [startingDay](starting-day.md): [StartingDay](../-starting-day/index.md) |
| [useRangeSelection](use-range-selection.md) | [JVM]<br>val [useRangeSelection](use-range-selection.md): Boolean = false |
| [viewType](view-type.md) | [JVM]<br>val [viewType](view-type.md): [ViewType](../-view-type/index.md) |
