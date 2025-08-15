//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.appbar.ui](index.md)/[rememberFioriToolbarState](remember-fiori-toolbar-state.md)

# rememberFioriToolbarState

[JVM]\

@Composable

fun [~~rememberFioriToolbarState~~](remember-fiori-toolbar-state.md)(initial: Int = Int.MAX_VALUE): [FioriToolbarState](-fiori-toolbar-state/index.md)

---

### Deprecated

this method will not preserve state on orientation chagned 

#### Replace with

```kotlin
import com.sap.cloud.mobile.fiori.compose.appbar.ui

```
```kotlin
createToolbarState(keys=WhateverYouWantToObserveOrNothing){}
```
---

#### Return

The toolbarState on initial composing

#### Parameters

JVM

| | |
|---|---|
| initial | the initial height of toolbar |
