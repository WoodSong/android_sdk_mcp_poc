//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentAction](index.md)

# FioriAttachmentAction

open class [FioriAttachmentAction](index.md)(val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), val label: String? = null, val labelResId: Int? = null, val processor: [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md), val mimeType: Array&lt;String&gt; = arrayOf(MIMETYPE_ALL), val requiredPermissions: List&lt;String&gt;? = null, val appendDivider: Boolean = false)

The data model class holding information about an 'action' which will be used by [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md) and use the [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md) which has the ability to pick up the file resources attach them to [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md).

#### Parameters

JVM

| | |
|---|---|
| icon | the action icon was presented in bottom sheet or drop down menu |
| label | the action label was presented in bottom sheet or drop down menu |
| labelResId | the resource id of the action label. It will be ignored when the label is not null or empty |
| processor | the instance of the concrete class of [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md) which provide the ability to pick up the file resources |
| mimeType | the array of string for mimetype supported by the action. If the concrete class of  [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md) don't care the mimetype, it can be empty array. |
| requiredPermissions | the Android permissions should be required by this action |
| appendDivider | a Divider will be draw at below of this action in bottom sheet or drop down menu when it was true. |

#### Inheritors

| |
|---|
| [FioriAttachmentProgrammaticAction](../-fiori-attachment-programmatic-action/index.md) |
| [FioriAttachmentActionSelectDocuments](../-fiori-attachment-action-select-documents/index.md) |
| [FioriAttachmentActionSelectFile](../-fiori-attachment-action-select-file/index.md) |
| [FioriAttachmentActionSelectMedia](../-fiori-attachment-action-select-media/index.md) |
| [FioriAttachmentActionSelectPicture](../-fiori-attachment-action-select-picture/index.md) |
| [FioriAttachmentActionSelectVideo](../-fiori-attachment-action-select-video/index.md) |
| [FioriAttachmentActionTakePicture](../-fiori-attachment-action-take-picture/index.md) |
| [FioriAttachmentActionTakeVideo](../-fiori-attachment-action-take-video/index.md) |

## Constructors

| | |
|---|---|
| [FioriAttachmentAction](-fiori-attachment-action.md) | [JVM]<br>constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), label: String? = null, labelResId: Int? = null, processor: [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md), mimeType: Array&lt;String&gt; = arrayOf(MIMETYPE_ALL), requiredPermissions: List&lt;String&gt;? = null, appendDivider: Boolean = false) |

## Functions

| Name | Summary |
|---|---|
| [getLabel](get-label.md) | [JVM]<br>@Composable<br>fun [getLabel](get-label.md)(): String |

## Properties

| Name | Summary |
|---|---|
| [appendDivider](append-divider.md) | [JVM]<br>val [appendDivider](append-divider.md): Boolean = false |
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) |
| [label](label.md) | [JVM]<br>val [label](label.md): String? = null |
| [labelResId](label-res-id.md) | [JVM]<br>val [labelResId](label-res-id.md): Int? = null |
| [mimeType](mime-type.md) | [JVM]<br>val [mimeType](mime-type.md): Array&lt;String&gt; |
| [processor](processor.md) | [JVM]<br>val [processor](processor.md): [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md) |
| [requiredPermissions](required-permissions.md) | [JVM]<br>val [requiredPermissions](required-permissions.md): List&lt;String&gt;? = null |
