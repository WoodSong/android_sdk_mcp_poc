//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.ui](index.md)/[FioriCalendarExpandableViewHandle](-fiori-calendar-expandable-view-handle.md)

# FioriCalendarExpandableViewHandle

[JVM]\

@Composable

fun [FioriCalendarExpandableViewHandle](-fiori-calendar-expandable-view-handle.md)(state: [FioriCalendarState](-fiori-calendar-state/index.md), setDragModifier: Boolean, styles: [FioriCalendarStyles](-fiori-calendar-styles/index.md) = FioriCalendarDefaults.styles(), colors: [FioriCalendarColors](-fiori-calendar-colors/index.md) = FioriCalendarDefaults.colors())

A Composable function to display the handle when [FioriCalendar](-fiori-calendar.md) is in [ViewType.EXPANDABLE](../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/-e-x-p-a-n-d-a-b-l-e/index.md) view. This handle allows the user to drag to expand and collapse the Calendar.

#### Parameters

JVM

| | |
|---|---|
| state | the [FioriCalendarState](-fiori-calendar-state/index.md) or [rememberFioriCalendarState](remember-fiori-calendar-state.md). |
| setDragModifier | whether to set the [expandableDragModifier](expandable-drag-modifier.md) on the handle or not. |
| styles | the [FioriCalendarStyles](-fiori-calendar-styles/index.md) object to customize the styles of the Fiori Calendar handle. |
| colors | the [FioriCalendarColors](-fiori-calendar-colors/index.md) object to customize the colors of the Fiori Calendar handle. |
