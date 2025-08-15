//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../../index.md)/[FioriAttachmentActionProcessorBuilder](../index.md)/[Companion](index.md)/[buildCapturePictureActionProcessor](build-capture-picture-action-processor.md)

# buildCapturePictureActionProcessor

[JVM]\

@Composable

fun [buildCapturePictureActionProcessor](build-capture-picture-action-processor.md)(uri: @Composable() -&gt; Uri, resultHandler: [FioriAttachmentActionResultHandler](../../-fiori-attachment-action-result-handler/index.md) = FioriAttachmentActionResultHandler(), onPreExecute: @Composable([FioriAttachmentAction](../../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), MutableState&lt;Boolean&gt;, MutableState&lt;Boolean&gt;) -&gt; Unit? = null): [FioriAttachmentCapturePictureActionProcessor](../../-fiori-attachment-capture-picture-action-processor/index.md)

Builds the [FioriAttachmentCapturePictureActionProcessor](../../-fiori-attachment-capture-picture-action-processor/index.md) which was used to capture the image via camera

#### Parameters

JVM

| | |
|---|---|
| uri | lambda expression to get the uri of the file use to store the captured image. |
| resultHandler | a [FioriAttachmentActionResultHandler](../../-fiori-attachment-action-result-handler/index.md) use to attach the attachment |
| onPreExecute | An optional composable lambda expression is triggered before the `operator` lambda of [FioriAttachmentActionProcessor](../../-fiori-attachment-action-processor/index.md) is called. There are three parameters: The first one was an instance of FioriAttachmentAction. The second was a mutable boolean state indicating whether the pre-execute event has finished. By default, it was false and it must be set as true in pre-execute event. The third one was a mutable boolean state indicating whether the operator of [FioriAttachmentActionProcessor](../../-fiori-attachment-action-processor/index.md) can be executed. The default value was true and you can ignore it if you always need the next logic in 'operator' processed. |
