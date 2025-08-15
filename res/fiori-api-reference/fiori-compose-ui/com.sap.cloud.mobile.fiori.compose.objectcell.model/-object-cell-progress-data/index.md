//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[ObjectCellProgressData](index.md)

# ObjectCellProgressData

[JVM]\
data class [ObjectCellProgressData](index.md)(var progress: MutableState&lt;Float&gt;? = null, var progressType: MutableState&lt;[ProgressType](../-progress-type/index.md)&gt;? = null, var isIndeterminate: MutableState&lt;Boolean&gt;? = null, var progressDescription: MutableState&lt;String&gt;? = null, var isInProgress: MutableState&lt;Boolean&gt;? = null, var progressState: MutableState&lt;[FioriProgressIndicatorState.ProgressState](../../com.sap.cloud.mobile.fiori.compose.progressindicator/-fiori-progress-indicator-state/-progress-state/index.md)&gt; = mutableStateOf(FioriProgressIndicatorState.ProgressState.STATE_INDETERMINATE))

Progress data for ObjectCell

## Constructors

| | |
|---|---|
| [ObjectCellProgressData](-object-cell-progress-data.md) | [JVM]<br>constructor(progress: MutableState&lt;Float&gt;? = null, progressType: MutableState&lt;[ProgressType](../-progress-type/index.md)&gt;? = null, isIndeterminate: MutableState&lt;Boolean&gt;? = null, progressDescription: MutableState&lt;String&gt;? = null, isInProgress: MutableState&lt;Boolean&gt;? = null, progressState: MutableState&lt;[FioriProgressIndicatorState.ProgressState](../../com.sap.cloud.mobile.fiori.compose.progressindicator/-fiori-progress-indicator-state/-progress-state/index.md)&gt; = mutableStateOf(FioriProgressIndicatorState.ProgressState.STATE_INDETERMINATE)) |

## Functions

| Name | Summary |
|---|---|
| [circularProgressEnabled](circular-progress-enabled.md) | [JVM]<br>fun [circularProgressEnabled](circular-progress-enabled.md)(): Boolean |
| [linearProgressEnabled](linear-progress-enabled.md) | [JVM]<br>fun [linearProgressEnabled](linear-progress-enabled.md)(): Boolean |

## Properties

| Name | Summary |
|---|---|
| [isIndeterminate](is-indeterminate.md) | [JVM]<br>var [isIndeterminate](is-indeterminate.md): MutableState&lt;Boolean&gt;? |
| [isInProgress](is-in-progress.md) | [JVM]<br>var [isInProgress](is-in-progress.md): MutableState&lt;Boolean&gt;? |
| [progress](progress.md) | [JVM]<br>var [progress](progress.md): MutableState&lt;Float&gt;? |
| [progressDescription](progress-description.md) | [JVM]<br>var [progressDescription](progress-description.md): MutableState&lt;String&gt;? |
| [progressState](progress-state.md) | [JVM]<br>var [progressState](progress-state.md): MutableState&lt;[FioriProgressIndicatorState.ProgressState](../../com.sap.cloud.mobile.fiori.compose.progressindicator/-fiori-progress-indicator-state/-progress-state/index.md)&gt; |
| [progressType](progress-type.md) | [JVM]<br>var [progressType](progress-type.md): MutableState&lt;[ProgressType](../-progress-type/index.md)&gt;? |
