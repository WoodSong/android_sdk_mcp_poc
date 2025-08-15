//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.calendar.ui](index.md)/[fioriCalendarGetYear](fiori-calendar-get-year.md)

# fioriCalendarGetYear

[JVM]\
fun [fioriCalendarGetYear](fiori-calendar-get-year.md)(state: [FioriCalendarState](-fiori-calendar-state/index.md)): String

Get the currently visible year.

#### Return

the currently visible year as a String.

#### Parameters

JVM

| | |
|---|---|
| state | the [FioriCalendarState](-fiori-calendar-state/index.md) or [rememberFioriCalendarState](remember-fiori-calendar-state.md). |

[JVM]\
fun [~~fioriCalendarGetYear~~](fiori-calendar-get-year.md)(state: [FioriCalendarState](-fiori-calendar-state/index.md), pattern: String = &quot;yyyy&quot;): String

---

### Deprecated

pattern parameter is no longer used

#### Replace with

```kotlin
fioriCalendarGetYear(state)
```
---
