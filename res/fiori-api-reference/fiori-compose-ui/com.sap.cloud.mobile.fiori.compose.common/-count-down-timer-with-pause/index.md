//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../index.md)/[CountDownTimerWithPause](index.md)

# CountDownTimerWithPause

[JVM]\
open class [CountDownTimerWithPause](index.md)(val millisInFuture: Long, val countDownInterval: Long)

## Constructors

| | |
|---|---|
| [CountDownTimerWithPause](-count-down-timer-with-pause.md) | [JVM]<br>constructor(millisInFuture: Long, countDownInterval: Long) |

## Functions

| Name | Summary |
|---|---|
| [cancel](cancel.md) | [JVM]<br>open fun [cancel](cancel.md)() |
| [dispose](dispose.md) | [JVM]<br>fun [dispose](dispose.md)() |
| [onFinish](on-finish.md) | [JVM]<br>open fun [onFinish](on-finish.md)() |
| [onTick](on-tick.md) | [JVM]<br>open fun [onTick](on-tick.md)(millisUntilFinished: Long) |
| [pause](pause.md) | [JVM]<br>open fun [pause](pause.md)() |
| [resume](resume.md) | [JVM]<br>fun [resume](resume.md)() |
| [start](start.md) | [JVM]<br>fun [start](start.md)() |

## Properties

| Name | Summary |
|---|---|
| [countDownInterval](count-down-interval.md) | [JVM]<br>val [countDownInterval](count-down-interval.md): Long |
| [mHandler](m-handler.md) | [JVM]<br>val [mHandler](m-handler.md): Handler |
| [millisInFuture](millis-in-future.md) | [JVM]<br>val [millisInFuture](millis-in-future.md): Long |
