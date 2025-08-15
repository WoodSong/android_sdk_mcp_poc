//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../../index.md)/[FioriAttachmentActionProcessorBuilder](../index.md)/[Companion](index.md)/[buildSelectSingleFileActionProcessor](build-select-single-file-action-processor.md)

# buildSelectSingleFileActionProcessor

[JVM]\

@Composable

fun [buildSelectSingleFileActionProcessor](build-select-single-file-action-processor.md)(resultHandler: [FioriAttachmentActionResultHandler](../../-fiori-attachment-action-result-handler/index.md) = FioriAttachmentActionResultHandler(), onPreExecute: @Composable([FioriAttachmentAction](../../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), MutableState&lt;Boolean&gt;, MutableState&lt;Boolean&gt;) -&gt; Unit? = null): [FioriAttachmentActionProcessor](../../-fiori-attachment-action-processor/index.md)

Builds the [FioriAttachmentActionProcessor](../../-fiori-attachment-action-processor/index.md) which can be used to pick up a single resources

#### Parameters

JVM

| | |
|---|---|
| resultHandler | a [FioriAttachmentActionResultHandler](../../-fiori-attachment-action-result-handler/index.md) use to attach the attachment |
| onPreExecute | An optional composable lambda expression is triggered before the `operator` lambda of [FioriAttachmentActionProcessor](../../-fiori-attachment-action-processor/index.md) is called. There are three parameters: The first one was an instance of FioriAttachmentAction. The second was a mutable boolean state indicating whether the pre-execute event has finished. By default, it was false and it must be set as true in pre-execute event. The third one was a mutable boolean state indicating whether the operator of [FioriAttachmentActionProcessor](../../-fiori-attachment-action-processor/index.md) can be executed. The default value was true and you can ignore it if you always need the next logic in 'operator' processed. |
