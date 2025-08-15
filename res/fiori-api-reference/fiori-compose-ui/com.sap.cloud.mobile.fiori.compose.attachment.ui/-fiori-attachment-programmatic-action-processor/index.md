//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](../index.md)/[FioriAttachmentProgrammaticActionProcessor](index.md)

# FioriAttachmentProgrammaticActionProcessor

abstract class [~~FioriAttachmentProgrammaticActionProcessor~~](index.md)(val resultHandler: [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) = FioriAttachmentActionResultHandler()) : [FioriAttachmentActionProcessor](../-fiori-attachment-action-processor/index.md)---

### Deprecated

Deprecated

#### Replace with

```kotlin
FioriAttachmentActionProcessor
```
---

The abstract class to present the ability to pick up the resources programmatically

#### Parameters

JVM

| | |
|---|---|
| resultHandler | a [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) use to attach the attachment |

## Constructors

| | |
|---|---|
| [FioriAttachmentProgrammaticActionProcessor](-fiori-attachment-programmatic-action-processor.md) | [JVM]<br>constructor(resultHandler: [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) = FioriAttachmentActionResultHandler()) |

## Functions

| Name | Summary |
|---|---|
| [runAction](../-fiori-attachment-action-processor/run-action.md) | [JVM]<br>open fun [runAction](../-fiori-attachment-action-processor/run-action.md)(context: Context, action: [FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md))<br>To execute the action to pick up the resources when and only when there is no composable callback function 'operator' |

## Properties

| Name | Summary |
|---|---|
| [onPreExecute](../-fiori-attachment-action-processor/on-pre-execute.md) | [JVM]<br>val [onPreExecute](../-fiori-attachment-action-processor/on-pre-execute.md): @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), MutableState&lt;Boolean&gt;, MutableState&lt;Boolean&gt;) -&gt; Unit? = null |
| [operator](../-fiori-attachment-action-processor/operator.md) | [JVM]<br>val [operator](../-fiori-attachment-action-processor/operator.md): @Composable([FioriAttachmentAction](../../com.sap.cloud.mobile.fiori.compose.attachment.model/-fiori-attachment-action/index.md), () -&gt; Unit) -&gt; Unit? = null |
| [resultHandler](../-fiori-attachment-action-processor/result-handler.md) | [JVM]<br>val [resultHandler](../-fiori-attachment-action-processor/result-handler.md): [FioriAttachmentActionResultHandler](../-fiori-attachment-action-result-handler/index.md) |
