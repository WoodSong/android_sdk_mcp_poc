//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.ui](index.md)/[expandableDragModifier](expandable-drag-modifier.md)

# expandableDragModifier

[JVM]\
fun Modifier.[expandableDragModifier](expandable-drag-modifier.md)(state: [FioriCalendarState](-fiori-calendar-state/index.md)): Modifier

Modifier which detects drag motion when [FioriCalendar](-fiori-calendar.md) is in [ViewType.EXPANDABLE](../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/-e-x-p-a-n-d-a-b-l-e/index.md) view and switches from [ViewType.WEEK](../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/-w-e-e-k/index.md) view to [ViewType.MONTH](../com.sap.cloud.mobile.fiori.compose.calendar.model/-view-type/-m-o-n-t-h/index.md) view and vice-versa based on the drag motion.

#### Parameters

JVM

| | |
|---|---|
| state | the [FioriCalendarState](-fiori-calendar-state/index.md) or [rememberFioriCalendarState](remember-fiori-calendar-state.md). |
