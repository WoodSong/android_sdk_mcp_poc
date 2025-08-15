//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.vision](../index.md)/[Detector](index.md)

# Detector

abstract class [Detector](index.md)&lt;[T1](index.md), [T2](index.md) : [DetectorConfig](../-detector-config/index.md)&gt;(val enableCapture: Boolean = false)

#### Parameters

JVM

| | |
|---|---|
| T1 | The detection result type of [detectImageAndAnswerMultiple](detect-image-and-answer-multiple.md) |
| T2 | The configuration type to be applied to the detector. |

## Constructors

| | |
|---|---|
| [Detector](-detector.md) | [JVM]<br>constructor(enableCapture: Boolean = false) |

## Functions

| Name | Summary |
|---|---|
| [applyConfiguration](apply-configuration.md) | [JVM]<br>open fun [applyConfiguration](apply-configuration.md)(config: [T2](index.md)) |
| [detectImageAndAnswerMultiple](detect-image-and-answer-multiple.md) | [JVM]<br>open fun [detectImageAndAnswerMultiple](detect-image-and-answer-multiple.md)(input: InputImage, countDownLatch: CountDownLatch, block: (List&lt;[T1](index.md)&gt;?) -&gt; Unit)<br>Detect image and answer with the multiple detection results. This method is supposed used in stream flow, so CountDownLatch is used to ensure the subsequent feeding will not come before the current detection result is returned |
| [detectImageAndAnswerSingle](detect-image-and-answer-single.md) | [JVM]<br>open fun [detectImageAndAnswerSingle](detect-image-and-answer-single.md)(uri: Uri, context: Context, block: ([T1](index.md)?) -&gt; Unit)<br>Detect picture from uri, which is supposed to be loaded from photo library. And it is assumed not to be synchronized-required<br>[JVM]<br>open fun [detectImageAndAnswerSingle](detect-image-and-answer-single.md)(input: InputImage, countDownLatch: CountDownLatch, block: ([T1](index.md)?) -&gt; Unit)<br>Detect image and answer with the unique detection result. This method is supposed used in stream flow, so CountDownLatch is used to ensure the subsequent feeding will not come before the current detection result is returned |
| [savePicture](save-picture.md) | [JVM]<br>fun [savePicture](save-picture.md)() |
| [stop](stop.md) | [JVM]<br>abstract fun [stop](stop.md)() |

## Properties

| Name | Summary |
|---|---|
| [enableCapture](enable-capture.md) | [JVM]<br>val [enableCapture](enable-capture.md): Boolean = false |
