//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.ui](index.md)/[fioriCalendarUpdateSelectedDate](fiori-calendar-update-selected-date.md)

# fioriCalendarUpdateSelectedDate

[JVM]\
fun [fioriCalendarUpdateSelectedDate](fiori-calendar-update-selected-date.md)(state: [FioriCalendarState](-fiori-calendar-state/index.md), date: Date, startDate: Date = state.startDate, endDate: Date = state.endDate)

Update the selected date. If the selected date is beyond the startDate or endDate, the startDate or endDate is selected respectively. Note that this does not navigate to the week/month the selected date is in. In order to also do that, first call [fioriCalendarNavigateToDate](fiori-calendar-navigate-to-date.md) passing the selected date and then call this function with the same date.

#### Parameters

JVM

| | |
|---|---|
| state | the [FioriCalendarState](-fiori-calendar-state/index.md) or [rememberFioriCalendarState](remember-fiori-calendar-state.md). |
| date | the date to be selected. |
| startDate | the [FioriCalendarData.startDate](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/start-date.md) used. Default value is 10 years from today's date. |
| endDate | the [FioriCalendarData.endDate](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/end-date.md) used. Default value is 10 years from today's date. |
