//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.vision](../index.md)/[Detector](index.md)/[detectImageAndAnswerMultiple](detect-image-and-answer-multiple.md)

# detectImageAndAnswerMultiple

[JVM]\
open fun [detectImageAndAnswerMultiple](detect-image-and-answer-multiple.md)(input: InputImage, countDownLatch: CountDownLatch, block: (List&lt;[T1](index.md)&gt;?) -&gt; Unit)

Detect image and answer with the multiple detection results. This method is supposed used in stream flow, so CountDownLatch is used to ensure the subsequent feeding will not come before the current detection result is returned

#### Parameters

JVM

| |
|---|
| input |
| countDownLatch | the semaphore to be consumed on detection results are called back |
| block |
