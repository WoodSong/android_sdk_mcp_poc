//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.model](../index.md)/[FioriCalendarData](index.md)/[initialVisibleDate](initial-visible-date.md)

# initialVisibleDate

[JVM]\
val [initialVisibleDate](initial-visible-date.md): Date

#### Parameters

JVM

| | |
|---|---|
| initialVisibleDate | the week or month this date belongs to will be visible to the user when the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md) is opened. The default date is today's date. Note: This only sets the visible date on initial launch of the [FioriCalendar](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/-fiori-calendar.md).In order to change it later, use [fioriCalendarNavigateToDate](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/fiori-calendar-navigate-to-date.md). Also, the selected date may not lie in this week or month. In order to set the selected date as well, use the [initialSelectedDate](initial-selected-date.md) parameter on initialization or [fioriCalendarUpdateSelectedDate](../../com.sap.cloud.mobile.fiori.compose.calendar.ui/fiori-calendar-update-selected-date.md) for later changes. |
