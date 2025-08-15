//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentActionSelectMedia](index.md)

# FioriAttachmentActionSelectMedia

class [FioriAttachmentActionSelectMedia](index.md)(val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_format_shapes_24px), val label: String? = null, val labelResId: Int? = R.string.attachment_action_gallery, val mimeType: Array&lt;String&gt; = arrayOf(MIMETYPE_IMAGE, MIMETYPE_VIDEO, MIMETYPE_AUDIO), val processor: [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md), val requiredPermissions: List&lt;String&gt; = listOf(), val appendDivider: Boolean = false) : [FioriAttachmentAction](../-fiori-attachment-action/index.md)

The concrete class of [FioriAttachmentAction](../-fiori-attachment-action/index.md) and allows the user to select media files (images, videos, and audio files) from different sources and attach them to the [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md)

#### Parameters

JVM

| | |
|---|---|
| icon | the action icon was presented in bottom sheet or drop down menu |
| label | the action label was presented in bottom sheet or drop down menu |
| labelResId | the resource id of the action label. It will be ignored when the label is not null or empty |
| processor | the instance of [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md) which provide the ability to pick up the file resources. By default, [FioriAttachmentActionProcessorBuilder.buildSelectSingleFileActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor-builder/-companion/build-select-single-file-action-processor.md) and [FioriAttachmentActionProcessorBuilder.buildSelectMultiFilesActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor-builder/-companion/build-select-multi-files-action-processor.md) offer the default processor to pick up files. |
| mimeType | the array of string for mimetype supported by the action. If the concrete class of  [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md) don't care the mimetype, it can be empty array. |
| requiredPermissions | the Android permissions should be required by this action |
| appendDivider | a Divider will be draw at below of this action in bottom sheet or drop down menu when it was true. |

## Constructors

| | |
|---|---|
| [FioriAttachmentActionSelectMedia](-fiori-attachment-action-select-media.md) | [JVM]<br>constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_format_shapes_24px), label: String? = null, labelResId: Int? = R.string.attachment_action_gallery, mimeType: Array&lt;String&gt; = arrayOf(MIMETYPE_IMAGE, MIMETYPE_VIDEO, MIMETYPE_AUDIO), processor: [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md), requiredPermissions: List&lt;String&gt; = listOf(), appendDivider: Boolean = false) |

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
