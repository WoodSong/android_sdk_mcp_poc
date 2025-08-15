//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentCapturePictureActionProcessor](index.md)

# FioriAttachmentCapturePictureActionProcessor

class [FioriAttachmentCapturePictureActionProcessor](index.md)(val operator: @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), () -&gt; Unit) -&gt; Unit? = null, var uri: @Composable() -&gt; Uri, val resultHandler: [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) = FioriAttachmentActionResultHandler(), val onPreExecute: @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), MutableState&lt;Boolean&gt;, MutableState&lt;Boolean&gt;) -&gt; Unit? = null) : [FioriAttachmentCaptureMediaActionProcessor](../-fiori-attachment-capture-media-action-processor/index.md)

The concrete class of [FioriAttachmentActionProcessor](../-fiori-attachment-action-processor/index.md) use to capture the picture with camera

#### Parameters

JVM

| | |
|---|---|
| operator | a optional composable lambda expression to provide the ability to pick up the resources. There are two parameters: FioriAttachmentAction and a lambda expression for disposing of consumer |
| uri | a composable lambda expression to get the Uri of file to stored the captured video or image |
| resultHandler | a [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) use to attach the attachment |
| onPreExecute | An optional composable lambda expression is triggered before the `operator` lambda is called. There are three parameters: The first one was an instance of FioriAttachmentAction. The second was a mutable boolean state indicating whether the pre-execute event has finished. By default, it was false and it must be set as true in pre-execute event. The third one was a mutable boolean state indicating whether the operator of [FioriAttachmentActionProcessor](../-fiori-attachment-action-processor/index.md) can be executed. The default value was true and you can ignore it if you always need the next logic in 'operator' processed. |

## Constructors

| | |
|---|---|
| [FioriAttachmentCapturePictureActionProcessor](-fiori-attachment-capture-picture-action-processor.md) | [JVM]<br>constructor(operator: @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), () -&gt; Unit) -&gt; Unit? = null, uri: @Composable() -&gt; Uri, resultHandler: [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) = FioriAttachmentActionResultHandler(), onPreExecute: @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), MutableState&lt;Boolean&gt;, MutableState&lt;Boolean&gt;) -&gt; Unit? = null) |

## Functions

| Name | Summary |
|---|---|
| [runAction](../-fiori-attachment-capture-media-action-processor/run-action.md) | [JVM]<br>open override fun [runAction](../-fiori-attachment-capture-media-action-processor/run-action.md)(context: Context, action: [FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md))<br>To execute the action to pick up the resources |

## Properties

| Name | Summary |
|---|---|
| [onPreExecute](../-fiori-attachment-action-processor/on-pre-execute.md) | [JVM]<br>val [onPreExecute](../-fiori-attachment-action-processor/on-pre-execute.md): @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), MutableState&lt;Boolean&gt;, MutableState&lt;Boolean&gt;) -&gt; Unit? = null |
| [operator](../-fiori-attachment-action-processor/operator.md) | [JVM]<br>val [operator](../-fiori-attachment-action-processor/operator.md): @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), () -&gt; Unit) -&gt; Unit? = null |
| [resultHandler](../-fiori-attachment-action-processor/result-handler.md) | [JVM]<br>val [resultHandler](../-fiori-attachment-action-processor/result-handler.md): [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) |
| [uri](../-fiori-attachment-capture-media-action-processor/uri.md) | [JVM]<br>var [uri](../-fiori-attachment-capture-media-action-processor/uri.md): @Composable() -&gt; Uri |
