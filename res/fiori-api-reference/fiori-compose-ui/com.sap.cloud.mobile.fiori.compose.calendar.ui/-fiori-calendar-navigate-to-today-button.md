//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.ui](index.md)/[FioriCalendarNavigateToTodayButton](-fiori-calendar-navigate-to-today-button.md)

# FioriCalendarNavigateToTodayButton

[JVM]\

@Composable

fun [FioriCalendarNavigateToTodayButton](-fiori-calendar-navigate-to-today-button.md)(state: [FioriCalendarState](-fiori-calendar-state/index.md), scope: CoroutineScope = rememberCoroutineScope(), iconResId: Int = R.drawable.ic_sap_icon_appointment, contentDescription: String = stringResource(id = R.string.calendar_back_to_today_content_desc), onNavigationToTodayClick: () -&gt; Unit = { scope.launch { fioriCalendarNavigateToToday(state) } }, colors: [FioriCalendarColors](-fiori-calendar-colors/index.md) = FioriCalendarDefaults.colors())

A Composable function that adds the navigate to today button. This can be used in the [FioriCalendar](-fiori-calendar.md) headerActions parameter along with other actions.

#### Parameters

JVM

| | |
|---|---|
| state | the [FioriCalendarState](-fiori-calendar-state/index.md) or [rememberFioriCalendarState](remember-fiori-calendar-state.md). |
| scope | the CoroutineScope object. |
| iconResId | the resource id of the icon to be used for the button. A default icon is provided. |
| contentDescription | the content description for the button. A default content description is provided. |
| onNavigationToTodayClick | the click listener for the button. A default click listener is provided. |
| colors | the [FioriCalendarColors](-fiori-calendar-colors/index.md) object to customize the colors of the Fiori Calendar header. |
