//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentActionTakePicture](index.md)/[FioriAttachmentActionTakePicture](-fiori-attachment-action-take-picture.md)

# FioriAttachmentActionTakePicture

[JVM]\
constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_photo_camera_black_24dp), label: String? = null, labelResId: Int? = R.string.attachment_action_take_picture, mimeType: Array&lt;String&gt; = arrayOf(MIMETYPE_IMAGE), processor: [FioriAttachmentCapturePictureActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-capture-picture-action-processor/index.md), requiredPermissions: List&lt;String&gt; = if (Build.VERSION.SDK_INT &lt; Build.VERSION_CODES.TIRAMISU)
        listOf(
            Manifest.permission.CAMERA,
            Manifest.permission.WRITE_EXTERNAL_STORAGE
        )
    else
        listOf(Manifest.permission.CAMERA), appendDivider: Boolean = false)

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
