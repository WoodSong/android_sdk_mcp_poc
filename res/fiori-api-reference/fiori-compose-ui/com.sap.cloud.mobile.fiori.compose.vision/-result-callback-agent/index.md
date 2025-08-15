//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.vision](../index.md)/[ResultCallbackAgent](index.md)

# ResultCallbackAgent

[JVM]\
interface [ResultCallbackAgent](index.md)&lt;[T](index.md)&gt;

## Functions

| Name | Summary |
|---|---|
| [onMultiResultCaptured](on-multi-result-captured.md) | [JVM]<br>open fun [onMultiResultCaptured](on-multi-result-captured.md)(snapshot: Bitmap, results: List&lt;[T](index.md)&gt;) |
| [onMultiResultDetected](on-multi-result-detected.md) | [JVM]<br>open fun [onMultiResultDetected](on-multi-result-detected.md)(results: List&lt;[T](index.md)&gt;) |
| [onPictureTaken](on-picture-taken.md) | [JVM]<br>open fun [onPictureTaken](on-picture-taken.md)(executor: Executor, bitmap: Bitmap) |
| [onPictureTakenFailed](on-picture-taken-failed.md) | [JVM]<br>open fun [onPictureTakenFailed](on-picture-taken-failed.md)(message: String?) |
| [onResultDetected](on-result-detected.md) | [JVM]<br>open fun [onResultDetected](on-result-detected.md)(result: [T](index.md)) |
| [onResultNotFound](on-result-not-found.md) | [JVM]<br>open fun [onResultNotFound](on-result-not-found.md)(): Boolean |
