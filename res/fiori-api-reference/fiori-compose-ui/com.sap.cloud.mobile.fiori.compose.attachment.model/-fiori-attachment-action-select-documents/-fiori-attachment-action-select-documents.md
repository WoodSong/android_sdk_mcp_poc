//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.model](../index.md)/[FioriAttachmentActionSelectDocuments](index.md)/[FioriAttachmentActionSelectDocuments](-fiori-attachment-action-select-documents.md)

# FioriAttachmentActionSelectDocuments

[JVM]\
constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_insert_drive_file_black_24dp), label: String? = null, labelResId: Int? = R.string.attachment_action_attach_document, mimeType: Array&lt;String&gt; = arrayOf(MIMETYPE_PDF), processor: [FioriAttachmentActionProcessor](../../com.sap.cloud.mobile.fiori.compose.attachment.ui/-fiori-attachment-action-processor/index.md), requiredPermissions: List&lt;String&gt; = listOf(), appendDivider: Boolean = false)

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
