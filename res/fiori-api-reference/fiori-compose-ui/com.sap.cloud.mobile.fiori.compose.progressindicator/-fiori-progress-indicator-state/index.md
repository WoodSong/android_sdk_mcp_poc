//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.progressindicator](../index.md)/[FioriProgressIndicatorState](index.md)

# FioriProgressIndicatorState

[JVM]\
class [FioriProgressIndicatorState](index.md)(value: [FioriProgressIndicatorState.ProgressState](-progress-state/index.md) = ProgressState.STATE_INDETERMINATE)

State class to maintain the instance state for each compose object

## Constructors

| | |
|---|---|
| [FioriProgressIndicatorState](-fiori-progress-indicator-state.md) | [JVM]<br>constructor(value: [FioriProgressIndicatorState.ProgressState](-progress-state/index.md) = ProgressState.STATE_INDETERMINATE) |

## Types

| Name | Summary |
|---|---|
| [ProgressState](-progress-state/index.md) | [JVM]<br>enum [ProgressState](-progress-state/index.md) : Enum&lt;[FioriProgressIndicatorState.ProgressState](-progress-state/index.md)&gt; <br>STATE enumerator for the error/success and default states. |

## Properties

| Name | Summary |
|---|---|
| [bottomTextColor](bottom-text-color.md) | [JVM]<br>var [bottomTextColor](bottom-text-color.md): Color |
| [errorColor](error-color.md) | [JVM]<br>var [errorColor](error-color.md): Color |
| [errorState](error-state.md) | [JVM]<br>var [errorState](error-state.md): Boolean<br>getter method for the errorState. Intentionally put the set method to be private |
| [messageText](message-text.md) | [JVM]<br>var [messageText](message-text.md): String<br>getter and setter for the message |
| [progress](progress.md) | [JVM]<br>var [progress](progress.md): Float<br>getter method for the progress. Intentionally put the set method to be private |
| [progressIndicatorColor](progress-indicator-color.md) | [JVM]<br>var [progressIndicatorColor](progress-indicator-color.md): Color |
| [state](state.md) | [JVM]<br>var [state](state.md): [FioriProgressIndicatorState.ProgressState](-progress-state/index.md)<br>State getter setter function |
| [successColor](success-color.md) | [JVM]<br>var [successColor](success-color.md): Color |
| [successState](success-state.md) | [JVM]<br>var [successState](success-state.md): Boolean<br>getter method for the successState. Intentionally put the set method to be private |
| [trackColor](track-color.md) | [JVM]<br>var [trackColor](track-color.md): Color |
