//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.attachment.ui](index.md)/[FioriAttachmentDeletingConfirmDialog](-fiori-attachment-deleting-confirm-dialog.md)

# FioriAttachmentDeletingConfirmDialog

[JVM]\

@Composable

fun [FioriAttachmentDeletingConfirmDialog](-fiori-attachment-deleting-confirm-dialog.md)(title: String = stringResource(R.string.attachment_delete_dialog_title), description: String = stringResource(R.string.attachment_delete_dialog_desc), confirmButton: [FioriButtonContent](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md) = FioriButtonContent(
        title = stringResource(R.string.attachment_delete_dialog_confirm_but),
        description = stringResource(R.string.attachment_delete_dialog_confirm_but_desc)
    ), dismissButton: [FioriButtonContent](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md) = FioriButtonContent(
        title = stringResource(R.string.attachment_delete_dialog_dismiss_but),
        description = stringResource(R.string.attachment_delete_dialog_dismiss_but_dsec)
    ), onConfirmButtonClick: () -&gt; Unit = {}, onDismissButtonClick: () -&gt; Unit = {}, colors: [FioriAlertDialogColors](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-colors/index.md) = FioriAlertDialogDefaults.colors(), textStyles: [FioriAlertDialogTextStyles](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-text-styles/index.md) = FioriAlertDialogDefaults.textStyles(), styles: [FioriAlertDialogStyles](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-styles/index.md) = FioriAlertDialogDefaults.styles(), shape: Shape = MaterialTheme.shapes.medium, tonalElevation: Dp = AlertDialogDefaults.TonalElevation, properties: DialogProperties = DialogProperties())

The deleting confirm dialog

The dialog is used by [FioriAttachment](-fiori-attachment.md) when user tap 'delete' button try to delete an attachment item.

The [FioriAttachmentTestTags](-fiori-attachment-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| title | title of the dialog. |
| description | description text of the alert dialog. |
| confirmButton | optional instance of [FioriButtonContent](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md) to present the confirm button. |
| dismissButton | optional instance of [FioriButtonContent](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md) to present the dismiss button. |
| onConfirmButtonClick | Executes when user click the confirm button. |
| onDismissButtonClick | Executes when user click the dismiss button. |
| colors | [FioriAlertDialogColors](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-colors/index.md) that will be used to determine the color of the privacy notice parts. See [FioriAlertDialogDefaults.colors](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-defaults/colors.md) to customize |
| textStyles | [FioriAlertDialogTextStyles](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-text-styles/index.md) that will be used to determine the text style of the privacy notice. See [FioriAlertDialogDefaults.textStyles](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-defaults/text-styles.md) to customize |
| styles | [FioriAlertDialogStyles](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-styles/index.md) that will be used to determine the style of the privacy notice. E,g, the padding, height. See [FioriAlertDialogDefaults.styles](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-defaults/styles.md) to customize |
| shape | Defines the Dialog's shape. See AlertDialog |
| tonalElevation | See AlertDialog. |
| properties | Typically platform specific properties to further configure the dialog. See AlertDialog |
