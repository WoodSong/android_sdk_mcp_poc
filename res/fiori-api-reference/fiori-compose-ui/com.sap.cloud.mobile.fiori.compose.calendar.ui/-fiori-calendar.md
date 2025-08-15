//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.ui](index.md)/[FioriCalendar](-fiori-calendar.md)

# FioriCalendar

[JVM]\

@Composable

fun [FioriCalendar](-fiori-calendar.md)(modifier: Modifier = Modifier, state: [FioriCalendarState](-fiori-calendar-state/index.md) = rememberFioriCalendarState(), colors: [FioriCalendarColors](-fiori-calendar-colors/index.md) = FioriCalendarDefaults.colors(), textStyles: [FioriCalendarTextStyles](-fiori-calendar-text-styles/index.md) = FioriCalendarDefaults.textStyles(), styles: [FioriCalendarStyles](-fiori-calendar-styles/index.md) = FioriCalendarDefaults.styles(), headerNavigationIcon: @Composable() -&gt; Unit? = null, headerActions: @ComposableRowScope.() -&gt; Unit? = {
        Row {
            FioriCalendarHeaderDefaultActions(state, colors)
        }
    }, onDateSelectionChanged: (Date) -&gt; Unit? = null, onWeekOrMonthChanged: (Calendar) -&gt; Unit? = null, scrollViewHeightConstraint: Dp = 0.dp)

The Fiori Calendar Composable function. By default, it displays the current week with no date selected. The title displays the current month and year and has the navigate to today and navigate to previous and next week buttons. See [rememberFioriCalendarState](remember-fiori-calendar-state.md) and [FioriCalendarState](-fiori-calendar-state/index.md).

The [FioriCalendarTestTags](-fiori-calendar-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriCalendar](-fiori-calendar.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | optional modifier that is applied to the Fiori Calendar layout. |
| state | the [FioriCalendarState](-fiori-calendar-state/index.md) object to configure the Fiori Calendar. See [rememberFioriCalendarState](remember-fiori-calendar-state.md). |
| colors | optional [FioriCalendarColors](-fiori-calendar-colors/index.md) object to customize the colors of the Fiori Calendar. |
| textStyles | optional [FioriCalendarTextStyles](-fiori-calendar-text-styles/index.md) object to customize the text styles of the Fiori Calendar. |
| styles | optional [FioriCalendarStyles](-fiori-calendar-styles/index.md) object to customize the styles of the Fiori Calendar. |
| headerNavigationIcon | a Composable which can be used as the navigation or leading icon in the header. |
| headerActions | the set of Composable functions, laid out in a RowScope, which can be used as the trailing icons in the header. It is recommended to use not more than three Composable functions for space constraints. By default, the navigate to today and navigate to previous and next week or month buttons are used. |
| onDateSelectionChanged | callback invoked when user selects a new date. Note: This is only invoked when user changes the selected date by tapping on one. It is not invoked when the selected date is automatically changed when [FioriCalendarData.isSelectionPersistent](../com.sap.cloud.mobile.fiori.compose.calendar.model/-fiori-calendar-data/is-selection-persistent.md) is false. |
| onWeekOrMonthChanged | callback invoked when the week changes in [ViewType.WEEK](../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/-w-e-e-k/index.md) view or month changes in [ViewType.MONTH](../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/-m-o-n-t-h/index.md) view. |
| scrollViewHeightConstraint | the height available for the scrollable part of the calendar when using [ViewType.SCROLL](../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/-s-c-r-o-l-l/index.md) view. |
