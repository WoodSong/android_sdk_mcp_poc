//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentActionTakePicture](index.md)

# FioriAttachmentActionTakePicture

class [FioriAttachmentActionTakePicture](index.md)(val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_photo_camera_black_24dp), val label: String? = null, val labelResId: Int? = R.string.attachment_action_take_picture, val mimeType: Array&lt;String&gt; = arrayOf(MIMETYPE_IMAGE), val processor: [FioriAttachmentCapturePictureActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-capture-picture-action-processor/index.md), val requiredPermissions: List&lt;String&gt; = if (Build.VERSION.SDK_INT &lt; Build.VERSION_CODES.TIRAMISU)
        listOf(
            Manifest.permission.CAMERA,
            Manifest.permission.WRITE_EXTERNAL_STORAGE
        )
    else
        listOf(Manifest.permission.CAMERA), val appendDivider: Boolean = false) : [FioriAttachmentAction](../-fiori-attachment-action/index.md)

The concrete class of [FioriAttachmentAction](../-fiori-attachment-action/index.md) and allows the user to open the camera and capture an image and attach it to the [FioriAttachment](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment.md)

#### Parameters

JVM

| | |
|---|---|
| icon | the action icon was presented in bottom sheet or drop down menu |
| label | the action label was presented in bottom sheet or drop down menu |
| labelResId | the resource id of the action label. It will be ignored when the label is not null or empty |
| processor | the instance of [FioriAttachmentCapturePictureActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-capture-picture-action-processor/index.md) which provide the ability to open the camera and capture an image. See [FioriAttachmentActionProcessorBuilder.buildCapturePictureActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor-builder/-companion/build-capture-picture-action-processor.md) |
| mimeType | the array of string for mimetype supported by the action. If the concrete class of  [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md) don't care the mimetype, it can be empty array. |
| requiredPermissions | the Android permissions should be required by this action |
| appendDivider | a Divider will be draw at below of this action in bottom sheet or drop down menu when it was true. |

## Constructors

| | |
|---|---|
| [FioriAttachmentActionTakePicture](-fiori-attachment-action-take-picture.md) | [JVM]<br>constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_photo_camera_black_24dp), label: String? = null, labelResId: Int? = R.string.attachment_action_take_picture, mimeType: Array&lt;String&gt; = arrayOf(MIMETYPE_IMAGE), processor: [FioriAttachmentCapturePictureActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-capture-picture-action-processor/index.md), requiredPermissions: List&lt;String&gt; = if (Build.VERSION.SDK_INT &lt; Build.VERSION_CODES.TIRAMISU)         listOf(             Manifest.permission.CAMERA,             Manifest.permission.WRITE_EXTERNAL_STORAGE         )     else         listOf(Manifest.permission.CAMERA), appendDivider: Boolean = false) |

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
