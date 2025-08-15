//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.vision](../index.md)/[Detector](index.md)/[detectImageAndAnswerSingle](detect-image-and-answer-single.md)

# detectImageAndAnswerSingle

[JVM]\
open fun [detectImageAndAnswerSingle](detect-image-and-answer-single.md)(input: InputImage, countDownLatch: CountDownLatch, block: ([T1](index.md)?) -&gt; Unit)

Detect image and answer with the unique detection result. This method is supposed used in stream flow, so CountDownLatch is used to ensure the subsequent feeding will not come before the current detection result is returned

#### Parameters

JVM

| |
|---|
| input |
| countDownLatch | the semaphore to be consumed on detection result is called back |
| block |

[JVM]\
open fun [detectImageAndAnswerSingle](detect-image-and-answer-single.md)(uri: Uri, context: Context, block: ([T1](index.md)?) -&gt; Unit)

Detect picture from uri, which is supposed to be loaded from photo library. And it is assumed not to be synchronized-required

#### Parameters

JVM

| |
|---|
| uri |
| context |
| block |
