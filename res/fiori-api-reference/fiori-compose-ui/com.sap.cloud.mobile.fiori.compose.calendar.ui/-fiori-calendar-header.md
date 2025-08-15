//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.ui](index.md)/[FioriCalendarHeader](-fiori-calendar-header.md)

# FioriCalendarHeader

[JVM]\

@Composable

fun [FioriCalendarHeader](-fiori-calendar-header.md)(state: [FioriCalendarState](-fiori-calendar-state/index.md), title: String? = null, subtitle: String? = null, navigationIcon: @Composable() -&gt; Unit = {}, actions: @ComposableRowScope.() -&gt; Unit = {
        Row {
            FioriCalendarHeaderDefaultActions(state)
        }
    }, headerType: [HeaderType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-header-type/index.md) = HeaderType.START, colors: [FioriCalendarColors](-fiori-calendar-colors/index.md) = FioriCalendarDefaults.colors(), textStyles: [FioriCalendarTextStyles](-fiori-calendar-text-styles/index.md) = FioriCalendarDefaults.textStyles(), styles: [FioriCalendarStyles](-fiori-calendar-styles/index.md) = FioriCalendarDefaults.styles(), modifier: Modifier = Modifier)

Composable function for the header used in the [FioriCalendar](-fiori-calendar.md). This uses an AppBar to display the header components.

#### Parameters

JVM

| | |
|---|---|
| state | the [FioriCalendarState](-fiori-calendar-state/index.md) or [rememberFioriCalendarState](remember-fiori-calendar-state.md). |
| title | the title to display in the header. |
| subtitle | the subtitle to display in the header. |
| navigationIcon | a Composable which can be used as the navigation or leading icon in the header. |
| actions | the set of Composable functions, laid out in a RowScope, which can be used as the trailing icons in the header. It is recommended to use not more than three Composable functions for space constraints. By default, the navigate to today and navigate to previous and next week or month buttons are used. |
| headerType | the [HeaderType](../com.sap.cloud.mobile.fiori.compose.calendar.model/-header-type/index.md) which configures the style of [title](-fiori-calendar-header.md) and [subtitle](-fiori-calendar-header.md). The default value is [HeaderType.START](../com.sap.cloud.mobile.fiori.compose.calendar.model/-header-type/-s-t-a-r-t/index.md). |
| colors | the [FioriCalendarColors](-fiori-calendar-colors/index.md) object to customize the colors of the Fiori Calendar header. |
| textStyles | the [FioriCalendarTextStyles](-fiori-calendar-text-styles/index.md) object to customize the text styles of the Fiori Calendar header. |
| styles | optional [FioriCalendarStyles](-fiori-calendar-styles/index.md) object to customize the styles of the Fiori Calendar header. |
| modifier | optional modifier that is applied to the Fiori Calendar header. |
