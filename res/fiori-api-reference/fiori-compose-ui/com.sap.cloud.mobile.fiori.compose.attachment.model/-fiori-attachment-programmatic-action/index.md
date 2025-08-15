//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentProgrammaticAction](index.md)

# FioriAttachmentProgrammaticAction

class [FioriAttachmentProgrammaticAction](index.md)(val processor: [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md), val requiredPermissions: List&lt;String&gt; = listOf()) : [FioriAttachmentAction](../-fiori-attachment-action/index.md)

The [FioriAttachmentProgrammaticAction](index.md) allow you to set attachments programmatically. This action don't has the action label and icon. [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md) will NOT show it in bottom sheet or drop down menu.

an instance of [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md) was mandatory for this action. The action will be executed once and only once when the [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md) was composited.

To recommend use this programmatic action singly in [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md). But, [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md) also support to use it with other [FioriAttachmentAction](../-fiori-attachment-action/index.md) together. In this case, [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md) only take the last one [FioriAttachmentProgrammaticAction](index.md) to executing when there has more than one [FioriAttachmentProgrammaticAction](index.md)

#### Parameters

JVM

| | |
|---|---|
| processor | an instance of [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md) |
| requiredPermissions | the Android permissions should be required by this action |

## Constructors

| | |
|---|---|
| [FioriAttachmentProgrammaticAction](-fiori-attachment-programmatic-action.md) | [JVM]<br>constructor(processor: [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md), requiredPermissions: List&lt;String&gt; = listOf()) |

## Functions

| Name | Summary |
|---|---|
| [getLabel](../-fiori-attachment-action/get-label.md) | [JVM]<br>@Composable<br>fun [getLabel](../-fiori-attachment-action/get-label.md)(): String |

## Properties

| Name | Summary |
|---|---|
| [appendDivider](../-fiori-attachment-action/append-divider.md) | [JVM]<br>val [appendDivider](../-fiori-attachment-action/append-divider.md): Boolean = false |
| [icon](../-fiori-attachment-action/icon.md) | [JVM]<br>val [icon](../-fiori-attachment-action/icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) |
| [label](../-fiori-attachment-action/label.md) | [JVM]<br>val [label](../-fiori-attachment-action/label.md): String? = null |
| [labelResId](../-fiori-attachment-action/label-res-id.md) | [JVM]<br>val [labelResId](../-fiori-attachment-action/label-res-id.md): Int? = null |
| [mimeType](../-fiori-attachment-action/mime-type.md) | [JVM]<br>val [mimeType](../-fiori-attachment-action/mime-type.md): Array&lt;String&gt; |
| [processor](../-fiori-attachment-action/processor.md) | [JVM]<br>val [processor](../-fiori-attachment-action/processor.md): [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md) |
| [requiredPermissions](../-fiori-attachment-action/required-permissions.md) | [JVM]<br>val [requiredPermissions](../-fiori-attachment-action/required-permissions.md): List&lt;String&gt;? = null |
