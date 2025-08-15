//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.util](index.md)

# Package-level declarations

## Functions

| Name | Summary |
|---|---|
| [characterConversion](character-conversion.md) | [JVM]<br>fun [characterConversion](character-conversion.md)(label: String): String |
| [findMonthIndex](find-month-index.md) | [JVM]<br>fun [findMonthIndex](find-month-index.md)(calendarToMatch: Calendar, calendarList: List&lt;Calendar&gt;): Int |
| [findWeekIndex](find-week-index.md) | [JVM]<br>fun [findWeekIndex](find-week-index.md)(calendarToMatch: Calendar, calendarList: List&lt;Calendar&gt;): Int |
| [getCalendar](get-calendar.md) | [JVM]<br>fun [getCalendar](get-calendar.md)(locale: Locale, type: [CalendarType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-calendar-type/index.md) = CalendarType.GREGORIAN): Calendar |
| [getCalendarTypeLocale](get-calendar-type-locale.md) | [JVM]<br>fun [getCalendarTypeLocale](get-calendar-type-locale.md)(type: [CalendarType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-calendar-type/index.md)): ULocale |
| [getCurrentLocale](get-current-locale.md) | [JVM]<br>fun [getCurrentLocale](get-current-locale.md)(): Locale |
| [getDayInitialAndContentDesc](get-day-initial-and-content-desc.md) | [JVM]<br>fun [getDayInitialAndContentDesc](get-day-initial-and-content-desc.md)(day: Int, locale: Locale, format: Int): Pair&lt;String, String&gt; |
| [getDayStart](get-day-start.md) | [JVM]<br>fun [getDayStart](get-day-start.md)(date: Date, locale: Locale, type: [CalendarType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-calendar-type/index.md) = CalendarType.GREGORIAN): Date |
| [getDefaultStartEndDate](get-default-start-end-date.md) | [JVM]<br>fun [getDefaultStartEndDate](get-default-start-end-date.md)(locale: Locale, start: Boolean): Date |
| [getIndex](get-index.md) | [JVM]<br>fun [getIndex](get-index.md)(viewType: [ViewType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/index.md), calendarToMatch: Calendar, calendarList: List&lt;Calendar&gt;, locale: Locale, startingDay: [StartingDay](../com.sap.cloud.mobile.fiori.compose.calendar.model/-starting-day/index.md), type: [CalendarType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-calendar-type/index.md) = CalendarType.GREGORIAN): Int |
| [getVisibleCalendar](get-visible-calendar.md) | [JVM]<br>fun [getVisibleCalendar](get-visible-calendar.md)(date: Date, locale: Locale, type: [CalendarType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-calendar-type/index.md) = CalendarType.GREGORIAN): Calendar |
| [getVisibleCalendarEnd](get-visible-calendar-end.md) | [JVM]<br>fun [getVisibleCalendarEnd](get-visible-calendar-end.md)(cal: Calendar, date: Date, startingDay: [StartingDay](../com.sap.cloud.mobile.fiori.compose.calendar.model/-starting-day/index.md), viewType: [ViewType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/index.md)) |
| [getVisibleCalendarStart](get-visible-calendar-start.md) | [JVM]<br>fun [getVisibleCalendarStart](get-visible-calendar-start.md)(cal: Calendar, date: Date, startingDay: [StartingDay](../com.sap.cloud.mobile.fiori.compose.calendar.model/-starting-day/index.md), viewType: [ViewType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/index.md)) |
| [getWeekEnd](get-week-end.md) | [JVM]<br>fun [getWeekEnd](get-week-end.md)(cal: Calendar, startingDay: [StartingDay](../com.sap.cloud.mobile.fiori.compose.calendar.model/-starting-day/index.md)) |
| [getWeekLabels](get-week-labels.md) | [JVM]<br>fun [getWeekLabels](get-week-labels.md)(startingDay: [StartingDay](../com.sap.cloud.mobile.fiori.compose.calendar.model/-starting-day/index.md)): List&lt;Int&gt; |
| [getWeekStart](get-week-start.md) | [JVM]<br>fun [getWeekStart](get-week-start.md)(cal: Calendar, startingDay: [StartingDay](../com.sap.cloud.mobile.fiori.compose.calendar.model/-starting-day/index.md)) |
| [hasVisibleSpecialDate](has-visible-special-date.md) | [JVM]<br>fun [hasVisibleSpecialDate](has-visible-special-date.md)(dates: List&lt;Pair&lt;Date, Int&gt;&gt;, cal: Calendar, locale: Locale, type: [CalendarType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-calendar-type/index.md), startingDay: [StartingDay](../com.sap.cloud.mobile.fiori.compose.calendar.model/-starting-day/index.md), viewType: [ViewType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/index.md)): Boolean |
| [isSameDate](is-same-date.md) | [JVM]<br>fun [isSameDate](is-same-date.md)(currentCalendar: Calendar, calendar: Calendar, locale: Locale = getCurrentLocale(), type: [CalendarType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-calendar-type/index.md) = CalendarType.GREGORIAN): Boolean |
| [isSameMonthDate](is-same-month-date.md) | [JVM]<br>fun [isSameMonthDate](is-same-month-date.md)(currentCalendar: Calendar, calendar: Calendar, locale: Locale = getCurrentLocale(), type: [CalendarType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-calendar-type/index.md) = CalendarType.GREGORIAN): Boolean |
| [isSameWeekDate](is-same-week-date.md) | [JVM]<br>fun [isSameWeekDate](is-same-week-date.md)(currentCalendar: Calendar, calendar: Calendar, locale: Locale, startingDay: [StartingDay](../com.sap.cloud.mobile.fiori.compose.calendar.model/-starting-day/index.md), type: [CalendarType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-calendar-type/index.md) = CalendarType.GREGORIAN): Boolean |
