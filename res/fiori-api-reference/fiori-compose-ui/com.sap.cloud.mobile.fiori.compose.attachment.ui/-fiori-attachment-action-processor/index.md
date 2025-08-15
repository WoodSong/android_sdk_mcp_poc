//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentActionProcessor](index.md)

# FioriAttachmentActionProcessor

open class [FioriAttachmentActionProcessor](index.md)(val resultHandler: [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) = FioriAttachmentActionResultHandler(), val operator: @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), () -&gt; Unit) -&gt; Unit? = null, val onPreExecute: @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), MutableState&lt;Boolean&gt;, MutableState&lt;Boolean&gt;) -&gt; Unit? = null)

The class to present the ability to pick up the resources and notify the [FioriAttachment](../-fiori-attachment.md) that resources were attached by given [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md)

It will be used by the concrete class of [FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md). See: [FioriAttachmentActionSelectDocuments](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action-select-documents/index.md), [FioriAttachmentActionSelectFile](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action-select-file/index.md), [FioriAttachmentActionSelectMedia](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action-select-media/index.md), [FioriAttachmentActionSelectPicture](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action-select-picture/index.md), [FioriAttachmentActionSelectVideo](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action-select-video/index.md), [FioriAttachmentActionTakePicture](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action-take-video/index.md), [FioriAttachmentProgrammaticAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-programmatic-action/index.md)

An optional composable lambda expression, processor, can be set to [FioriAttachmentActionProcessor](index.md), and it will be triggered when the related action is fired. For example, when the end-user clicks the menu item on the menu that lists all visible [FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md).

This lambda expression takes two parameters: an instance of [FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md) that represents the current running action.

Another lambda expression is used for disposing of the consumer, and it should be called when your composable function is finished. For example, call it when your dialog is dismissed.

You can also provide a concrete class of [FioriAttachmentActionProcessor](index.md) and override the non-composable function 'runAction' method to handle the logic of picking up resource files. The method 'runAction' will only be executed when the optional composable lambda expression 'operator' is null.

To broadcast the event that there are resources attached, you can use the [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) from the action's processor. For example, action.processor.resultHandler.onResultAttach. Furthermore, a concrete class of [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) can be used to handle the attachment display format. For more details, please refer to [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md)

#### Parameters

JVM

| | |
|---|---|
| resultHandler | a [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) use to attach the attachment |
| operator | an optional composable lambda expression to provide the ability to pick up the resources. There are two parameters: FioriAttachmentAction and a lambda expression for disposing of consumer |
| onPreExecute | An optional composable lambda expression is triggered before the `operator` lambda is called. There are three parameters: The first one was an instance of FioriAttachmentAction. The second was a mutable boolean state indicating whether the pre-execute event has finished. By default, it was false and it must be set as true in pre-execute event. The third one was a mutable boolean state indicating whether the operator of [FioriAttachmentActionProcessor](index.md) can be executed. The default value was true and you can ignore it if you always need the next logic in 'operator' processed. |

#### Inheritors

| |
|---|
| [FioriAttachmentCaptureMediaActionProcessor](../-fiori-attachment-capture-media-action-processor/index.md) |
| [FioriAttachmentProgrammaticActionProcessor](../-fiori-attachment-programmatic-action-processor/index.md) |
| [FioriAttachmentSelectSingleFileActionProcessor](../-fiori-attachment-select-single-file-action-processor/index.md) |
| [FioriAttachmentSelectMultiFilesActionProcessor](../-fiori-attachment-select-multi-files-action-processor/index.md) |

## Constructors

| | |
|---|---|
| [FioriAttachmentActionProcessor](-fiori-attachment-action-processor.md) | [JVM]<br>constructor(resultHandler: [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) = FioriAttachmentActionResultHandler(), operator: @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), () -&gt; Unit) -&gt; Unit? = null, onPreExecute: @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), MutableState&lt;Boolean&gt;, MutableState&lt;Boolean&gt;) -&gt; Unit? = null) |

## Functions

| Name | Summary |
|---|---|
| [runAction](run-action.md) | [JVM]<br>open fun [runAction](run-action.md)(context: Context, action: [FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md))<br>To execute the action to pick up the resources when and only when there is no composable callback function 'operator' |

## Properties

| Name | Summary |
|---|---|
| [onPreExecute](on-pre-execute.md) | [JVM]<br>val [onPreExecute](on-pre-execute.md): @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), MutableState&lt;Boolean&gt;, MutableState&lt;Boolean&gt;) -&gt; Unit? = null |
| [operator](operator.md) | [JVM]<br>val [operator](operator.md): @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), () -&gt; Unit) -&gt; Unit? = null |
| [resultHandler](result-handler.md) | [JVM]<br>val [resultHandler](result-handler.md): [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) |
