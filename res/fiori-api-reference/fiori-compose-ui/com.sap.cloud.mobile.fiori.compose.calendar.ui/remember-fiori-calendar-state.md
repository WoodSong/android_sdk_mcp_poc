//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.ui](index.md)/[rememberFioriCalendarState](remember-fiori-calendar-state.md)

# rememberFioriCalendarState

[JVM]\

@Composable

fun [rememberFioriCalendarState](remember-fiori-calendar-state.md)(data: [FioriCalendarData](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) = FioriCalendarData()): [FioriCalendarState](-fiori-calendar-state/index.md)

Create and remember [FioriCalendarState](-fiori-calendar-state/index.md) for [FioriCalendar](-fiori-calendar.md). This should be used when the values passed to [FioriCalendarData](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) are not expected to change. Note: Using this function does not recompose the [FioriCalendar](-fiori-calendar.md) when any of the values in [FioriCalendarData](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) are changed. If changing the values and recomposition is required, use [FioriCalendarState](-fiori-calendar-state/index.md) directly.

#### Parameters

JVM

| | |
|---|---|
| data | [FioriCalendarData](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/index.md) object to configure the [FioriCalendar](-fiori-calendar.md). |
