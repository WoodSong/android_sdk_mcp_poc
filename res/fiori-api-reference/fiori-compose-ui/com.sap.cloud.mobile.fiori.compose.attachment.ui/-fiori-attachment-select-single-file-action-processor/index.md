//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentSelectSingleFileActionProcessor](index.md)

# FioriAttachmentSelectSingleFileActionProcessor

class [~~FioriAttachmentSelectSingleFileActionProcessor~~](index.md)(launcher: ManagedActivityResultLauncher&lt;Array&lt;String&gt;, Uri?&gt;, val resultHandler: [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) = FioriAttachmentActionResultHandler()) : [FioriAttachmentActionProcessor](../-fiori-attachment-action-processor/index.md)---

### Deprecated

deprecated

#### Replace with

```kotlin
FioriAttachmentActionProcessor
```
---

Use the ActivityResultContracts.OpenDocument() to pick up a single file and attach it to [FioriAttachment](../-fiori-attachment.md)

#### Parameters

JVM

| | |
|---|---|
| launcher | ManagedActivityResultLauncher<String>, Uri?> |
| resultHandler | a [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) use to attach the attachment |

## Constructors

| | |
|---|---|
| [FioriAttachmentSelectSingleFileActionProcessor](-fiori-attachment-select-single-file-action-processor.md) | [JVM]<br>constructor(launcher: ManagedActivityResultLauncher&lt;Array&lt;String&gt;, Uri?&gt;, resultHandler: [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) = FioriAttachmentActionResultHandler()) |

## Functions

| Name | Summary |
|---|---|
| [runAction](run-action.md) | [JVM]<br>open override fun [runAction](run-action.md)(context: Context, action: [FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md))<br>To execute the action to pick up the resources |

## Properties

| Name | Summary |
|---|---|
| [onPreExecute](../-fiori-attachment-action-processor/on-pre-execute.md) | [JVM]<br>val [onPreExecute](../-fiori-attachment-action-processor/on-pre-execute.md): @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), MutableState&lt;Boolean&gt;, MutableState&lt;Boolean&gt;) -&gt; Unit? = null |
| [operator](../-fiori-attachment-action-processor/operator.md) | [JVM]<br>val [operator](../-fiori-attachment-action-processor/operator.md): @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), () -&gt; Unit) -&gt; Unit? = null |
| [resultHandler](../-fiori-attachment-action-processor/result-handler.md) | [JVM]<br>val [resultHandler](../-fiori-attachment-action-processor/result-handler.md): [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) |
