//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.ui](index.md)/[FioriCalendarPreviousNextNavigationButtons](-fiori-calendar-previous-next-navigation-buttons.md)

# FioriCalendarPreviousNextNavigationButtons

[JVM]\

@Composable

fun [FioriCalendarPreviousNextNavigationButtons](-fiori-calendar-previous-next-navigation-buttons.md)(state: [FioriCalendarState](-fiori-calendar-state/index.md), scope: CoroutineScope = rememberCoroutineScope(), previousButtonIconResId: Int = R.drawable.ic_sap_icon_navigation_left_arrow, nextButtonIconResId: Int = R.drawable.ic_sap_icon_navigation_right_arrow, previousButtonContentDescription: String = getDefaultButtonContentDescription(
        LocalContext.current,
        state.viewType,
        0
    ), nextButtonContentDescription: String = getDefaultButtonContentDescription(
        LocalContext.current,
        state.viewType,
        1
    ), onPreviousButtonClick: () -&gt; Unit = { scope.launch { fioriCalendarNavigateToPreviousWeekOrMonth(state) } }, onNextButtonClick: () -&gt; Unit = { scope.launch { fioriCalendarNavigateToNextWeekOrMonth(state) } }, colors: [FioriCalendarColors](-fiori-calendar-colors/index.md) = FioriCalendarDefaults.colors())

A Composable function that adds the navigate to previous and next week or month buttons. This can be used in the [FioriCalendar](-fiori-calendar.md) headerActions parameter along with other actions.

#### Parameters

JVM

| | |
|---|---|
| state | the [FioriCalendarState](-fiori-calendar-state/index.md) or [rememberFioriCalendarState](remember-fiori-calendar-state.md). |
| scope | the CoroutineScope object. |
| previousButtonIconResId | the resource id of the icon to be used for the navigate to previous week or month button. A default icon is provided. |
| nextButtonIconResId | the resource id of the icon to be used for the navigate to next week or month button. A default icon is provided. |
| previousButtonContentDescription | the content description for the navigate to previous week or month button. A default content description is provided. |
| nextButtonContentDescription | the content description for the navigate to next week or month button. A default content description is provided. |
| onPreviousButtonClick | the click listener for the navigate to previous week or month button. A default click listener is provided. |
| onNextButtonClick | the click listener for the navigate to next week or month button. A default click listener is provided. |
| colors | the [FioriCalendarColors](-fiori-calendar-colors/index.md) object to customize the colors of the Fiori Calendar header. |
