//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentActionProcessor](index.md)/[FioriAttachmentActionProcessor](-fiori-attachment-action-processor.md)

# FioriAttachmentActionProcessor

[JVM]\
constructor(resultHandler: [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) = FioriAttachmentActionResultHandler(), operator: @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), () -&gt; Unit) -&gt; Unit? = null, onPreExecute: @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), MutableState&lt;Boolean&gt;, MutableState&lt;Boolean&gt;) -&gt; Unit? = null)

#### Parameters

JVM

| | |
|---|---|
| resultHandler | a [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) use to attach the attachment |
| operator | an optional composable lambda expression to provide the ability to pick up the resources. There are two parameters: FioriAttachmentAction and a lambda expression for disposing of consumer |
| onPreExecute | An optional composable lambda expression is triggered before the `operator` lambda is called. There are three parameters: The first one was an instance of FioriAttachmentAction. The second was a mutable boolean state indicating whether the pre-execute event has finished. By default, it was false and it must be set as true in pre-execute event. The third one was a mutable boolean state indicating whether the operator of [FioriAttachmentActionProcessor](index.md) can be executed. The default value was true and you can ignore it if you always need the next logic in 'operator' processed. |
