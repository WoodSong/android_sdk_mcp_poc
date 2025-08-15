//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentActionTakeVideo](index.md)/[FioriAttachmentActionTakeVideo](-fiori-attachment-action-take-video.md)

# FioriAttachmentActionTakeVideo

[JVM]\
constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_sap_icon_video_call), label: String? = null, labelResId: Int? = R.string.attachment_action_capture_video, mimeType: Array&lt;String&gt; = arrayOf(MIMETYPE_VIDEO), processor: [FioriAttachmentCaptureVideoActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-capture-video-action-processor/index.md), requiredPermissions: List&lt;String&gt; = if (Build.VERSION.SDK_INT &lt; Build.VERSION_CODES.TIRAMISU)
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
| processor | the instance of [FioriAttachmentCaptureVideoActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-capture-video-action-processor/index.md) which provide the ability to open the camera and capture video. See [FioriAttachmentActionProcessorBuilder.buildCaptureVideoActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor-builder/-companion/build-capture-video-action-processor.md) |
| mimeType | the array of string for mimetype supported by the action. If the concrete class of [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md) don't care the mimetype, it can be empty array. |
| requiredPermissions | the Android permissions should be required by this action |
| appendDivider | a Divider will be draw at below of this action in bottom sheet or drop down menu when it was true. |
