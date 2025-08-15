//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.ui](index.md)/[fioriCalendarNavigateToDate](fiori-calendar-navigate-to-date.md)

# fioriCalendarNavigateToDate

[JVM]\
suspend fun [fioriCalendarNavigateToDate](fiori-calendar-navigate-to-date.md)(state: [FioriCalendarState](-fiori-calendar-state/index.md), date: Date, startingDay: [StartingDay](../com.sap.cloud.mobile.fiori.compose.calendar.model/-starting-day/index.md) = StartingDay.SUNDAY)

Navigate to a specific date. Note that when [FioriCalendarData.isSelectionPersistent](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/is-selection-persistent.md) is false, this does not select the specified date but will navigate to the week/month that date is in and select the date based on the same behavior observed when [FioriCalendarData.isSelectionPersistent](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/is-selection-persistent.md) is false. In order to select it as well, call [fioriCalendarUpdateSelectedDate](fiori-calendar-update-selected-date.md) after this function passing in the same date.

#### Parameters

JVM

| | |
|---|---|
| state | the [FioriCalendarState](-fiori-calendar-state/index.md) or [rememberFioriCalendarState](remember-fiori-calendar-state.md). |
| date | the date to navigate to. |
| startingDay | the [StartingDay](../com.sap.cloud.mobile.fiori.compose.calendar.model/-starting-day/index.md) used in the calendar. |
