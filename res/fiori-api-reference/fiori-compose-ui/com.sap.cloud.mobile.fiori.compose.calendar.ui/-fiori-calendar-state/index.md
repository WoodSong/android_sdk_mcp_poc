//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.ui](../index.md)/[FioriCalendarState](index.md)

# FioriCalendarState

class [FioriCalendarState](index.md)(val data: [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) = FioriCalendarData())

State for [FioriCalendar](../-fiori-calendar.md). This should be used when the values passed to [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) are expected to change and the [FioriCalendar](../-fiori-calendar.md) is required to be recomposed. If the values passed to [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) are not expected to be changed, use [rememberFioriCalendarState](../remember-fiori-calendar-state.md) instead. Note: Changing [FioriCalendarData.initialSelectedDate](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/initial-selected-date.md) and [FioriCalendarData.initialVisibleDate](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/initial-visible-date.md) do not lead to recomposition of the [FioriCalendar](../-fiori-calendar.md). In order to update those, use [fioriCalendarUpdateSelectedDate](../fiori-calendar-update-selected-date.md) and [fioriCalendarNavigateToDate](../fiori-calendar-navigate-to-date.md) respectively.

#### Parameters

JVM

| | |
|---|---|
| data | [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) object to configure the [FioriCalendar](../-fiori-calendar.md). |

## Constructors

| | |
|---|---|
| [FioriCalendarState](-fiori-calendar-state.md) | [JVM]<br>constructor(data: [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) = FioriCalendarData()) |

## Types

| Name | Summary |
|---|---|
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [calendarList](calendar-list.md) | [JVM]<br>lateinit var [calendarList](calendar-list.md): List&lt;Calendar&gt;<br>The list of Calendars. |
| [calendarTypeSwitched](calendar-type-switched.md) | [JVM]<br>lateinit var [calendarTypeSwitched](calendar-type-switched.md): MutableState&lt;Boolean&gt;<br>Boolean to check if the calendar type was switched. |
| [currentMonth](current-month.md) | [JVM]<br>lateinit var [currentMonth](current-month.md): MutableState&lt;String&gt;<br>The month currently visible to the user. |
| [currentYear](current-year.md) | [JVM]<br>lateinit var [currentYear](current-year.md): MutableState&lt;String&gt;<br>The year currently visible to the user. |
| [data](data.md) | [JVM]<br>val [data](data.md): [FioriCalendarData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) |
| [dateCleared](date-cleared.md) | [JVM]<br>lateinit var [dateCleared](date-cleared.md): MutableState&lt;Boolean&gt;<br>Boolean to check if the date selection is cleared. |
| [dateFormat](date-format.md) | [JVM]<br>val [dateFormat](date-format.md): String |
| [dayFormat](day-format.md) | [JVM]<br>val [dayFormat](day-format.md): Int |
| [enabled](enabled.md) | [JVM]<br>val [enabled](enabled.md): Boolean |
| [endDate](end-date.md) | [JVM]<br>val [endDate](end-date.md): Date |
| [expandableTypeSwitched](expandable-type-switched.md) | [JVM]<br>lateinit var [expandableTypeSwitched](expandable-type-switched.md): MutableState&lt;Boolean&gt;<br>Boolean to check if the expandable type was switched. |
| [expandableViewType](expandable-view-type.md) | [JVM]<br>lateinit var [expandableViewType](expandable-view-type.md): MutableState&lt;[ViewType](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/index.md)&gt;<br>The expandable view type(week or month) currently being used. |
| [firstMonth](first-month.md) | [JVM]<br>lateinit var [firstMonth](first-month.md): MutableState&lt;String&gt;<br>The first month specified in the subtitle. |
| [firstYear](first-year.md) | [JVM]<br>lateinit var [firstYear](first-year.md): MutableState&lt;String&gt;<br>The first year specified in the subtitle. |
| [hasVisibleSpecialDate](has-visible-special-date.md) | [JVM]<br>lateinit var [hasVisibleSpecialDate](has-visible-special-date.md): MutableState&lt;Boolean&gt;<br>Boolean to check if the visible calendar contains a special date. |
| [headerData](header-data.md) | [JVM]<br>val [headerData](header-data.md): [HeaderData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-header-data/index.md) |
| [initialExpandableViewType](initial-expandable-view-type.md) | [JVM]<br>val [initialExpandableViewType](initial-expandable-view-type.md): [ViewType](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/index.md) |
| [initialSelectedDate](initial-selected-date.md) | [JVM]<br>val [initialSelectedDate](initial-selected-date.md): Date |
| [initialSelectedRangeEndDate](initial-selected-range-end-date.md) | [JVM]<br>val [initialSelectedRangeEndDate](initial-selected-range-end-date.md): Date |
| [initialSelectedRangeStartDate](initial-selected-range-start-date.md) | [JVM]<br>val [initialSelectedRangeStartDate](initial-selected-range-start-date.md): Date |
| [initialVisibleDate](initial-visible-date.md) | [JVM]<br>val [initialVisibleDate](initial-visible-date.md): Date |
| [isDateDisabled](is-date-disabled.md) | [JVM]<br>val [isDateDisabled](is-date-disabled.md): (Date) -&gt; Boolean? |
| [isInitialLoad](is-initial-load.md) | [JVM]<br>lateinit var [isInitialLoad](is-initial-load.md): MutableState&lt;Boolean&gt;<br>Boolean to check if this is the calendar's first time loading in. |
| [isSelectionPersistent](is-selection-persistent.md) | [JVM]<br>val [isSelectionPersistent](is-selection-persistent.md): Boolean |
| [lazyListState](lazy-list-state.md) | [JVM]<br>lateinit var [lazyListState](lazy-list-state.md): LazyListState<br>The LazyListState for the Calendar LazyRow. |
| [legendData](legend-data.md) | [JVM]<br>val [legendData](legend-data.md): List&lt;[LegendData](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-legend-data/index.md)&gt; |
| [locale](locale.md) | [JVM]<br>val [locale](locale.md): Locale |
| [primaryCalendar](primary-calendar.md) | [JVM]<br>val [primaryCalendar](primary-calendar.md): [CalendarType](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-calendar-type/index.md) |
| [primaryCalendarConversion](primary-calendar-conversion.md) | [JVM]<br>val [primaryCalendarConversion](primary-calendar-conversion.md): (Date) -&gt; String? |
| [rangePickOn](range-pick-on.md) | [JVM]<br>lateinit var [rangePickOn](range-pick-on.md): MutableState&lt;Boolean&gt;<br>Keeps track of which selection the range picker is on. True means the first selection has been made. False means the calendar isn't in range picker mode, or the second selection has been made, and the next click will count as the first selection for another range. |
| [secondaryCalendar](secondary-calendar.md) | [JVM]<br>val [secondaryCalendar](secondary-calendar.md): [CalendarType](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-calendar-type/index.md) |
| [secondaryCalendarConversion](secondary-calendar-conversion.md) | [JVM]<br>val [secondaryCalendarConversion](secondary-calendar-conversion.md): (Date) -&gt; String? |
| [secondMonth](second-month.md) | [JVM]<br>lateinit var [secondMonth](second-month.md): MutableState&lt;String&gt;<br>The second month specified in the subtitle. |
| [secondYear](second-year.md) | [JVM]<br>lateinit var [secondYear](second-year.md): MutableState&lt;String&gt;<br>The second year specified in the subtitle. |
| [selectedDate](selected-date.md) | [JVM]<br>lateinit var [selectedDate](selected-date.md): MutableState&lt;Date&gt;<br>The selected date. |
| [selectedRange](selected-range.md) | [JVM]<br>lateinit var [selectedRange](selected-range.md): MutableState&lt;ArrayList&lt;Date&gt;&gt;<br>The list of dates within the selected range. |
| [selectedRangeEndDate](selected-range-end-date.md) | [JVM]<br>lateinit var [selectedRangeEndDate](selected-range-end-date.md): MutableState&lt;Date&gt;<br>The selected range end date. |
| [selectedRangeStartDate](selected-range-start-date.md) | [JVM]<br>lateinit var [selectedRangeStartDate](selected-range-start-date.md): MutableState&lt;Date&gt;<br>The selected range start date. |
| [showExpandableDragHandle](show-expandable-drag-handle.md) | [JVM]<br>val [showExpandableDragHandle](show-expandable-drag-handle.md): Boolean |
| [showMonthViewInLandscapeMode](show-month-view-in-landscape-mode.md) | [JVM]<br>val [showMonthViewInLandscapeMode](show-month-view-in-landscape-mode.md): Boolean |
| [showOutOfMonthDates](show-out-of-month-dates.md) | [JVM]<br>val [showOutOfMonthDates](show-out-of-month-dates.md): Boolean |
| [specialDates](special-dates.md) | [JVM]<br>val [specialDates](special-dates.md): List&lt;Pair&lt;Date, Int&gt;&gt; |
| [startDate](start-date.md) | [JVM]<br>val [startDate](start-date.md): Date |
| [startingDay](starting-day.md) | [JVM]<br>val [startingDay](starting-day.md): [StartingDay](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-starting-day/index.md) |
| [todayCalendarIndex](today-calendar-index.md) | [JVM]<br>lateinit var [todayCalendarIndex](today-calendar-index.md): MutableState&lt;Int&gt;<br>The index of today's date. |
| [type](type.md) | [JVM]<br>lateinit var [type](type.md): [ViewType](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/index.md)<br>The view type(week or month) currently being used. |
| [useRangeSelection](use-range-selection.md) | [JVM]<br>val [useRangeSelection](use-range-selection.md): Boolean |
| [viewType](view-type.md) | [JVM]<br>val [viewType](view-type.md): [ViewType](../../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/index.md) |
| [visibleCalendar](visible-calendar.md) | [JVM]<br>lateinit var [visibleCalendar](visible-calendar.md): MutableState&lt;Calendar&gt;<br>The calendar currently visible to the user. |
| [weekOrMonthSwitched](week-or-month-switched.md) | [JVM]<br>lateinit var [weekOrMonthSwitched](week-or-month-switched.md): MutableState&lt;Boolean&gt;<br>Boolean to check if the week or month was switched through navigation methods. |
