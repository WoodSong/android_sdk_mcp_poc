//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../index.md)/[DefaultFioriLifecycleObserver](index.md)

# DefaultFioriLifecycleObserver

[JVM]\
class [DefaultFioriLifecycleObserver](index.md)(onEvent: (Lifecycle.Event) -&gt; Unit? = null) : [FioriLifecycleObserver](../-fiori-lifecycle-observer/index.md)

Default implementation of [FioriLifecycleObserver](../-fiori-lifecycle-observer/index.md) that executes a callback when any lifecycle event occurs.

## Constructors

| | |
|---|---|
| [DefaultFioriLifecycleObserver](-default-fiori-lifecycle-observer.md) | [JVM]<br>constructor(onEvent: (Lifecycle.Event) -&gt; Unit? = null) |

## Functions

| Name | Summary |
|---|---|
| [onEvent](on-event.md) | [JVM]<br>open override fun [onEvent](on-event.md)(event: Lifecycle.Event)<br>Handles lifecycle events by invoking the listener callback. |
