//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.privacy](index.md)/[FioriPrivacyNoticeDialog](-fiori-privacy-notice-dialog.md)

# FioriPrivacyNoticeDialog

[JVM]\

@Composable

fun [FioriPrivacyNoticeDialog](-fiori-privacy-notice-dialog.md)(modifier: Modifier = Modifier, settings: [FioriPrivacyNoticeDialogSettings](-fiori-privacy-notice-dialog-settings/index.md), onDismiss: () -&gt; Unit = {}, onPositiveClick: () -&gt; Unit = {}, onNegativeClick: () -&gt; Unit = {}, colors: [FioriAlertDialogColors](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-colors/index.md) = FioriAlertDialogDefaults.colors(), textStyles: [FioriAlertDialogTextStyles](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-text-styles/index.md) = FioriAlertDialogDefaults.textStyles(), styles: [FioriAlertDialogStyles](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-styles/index.md) = FioriAlertDialogDefaults.styles(), onPositivePreClick: () -&gt; Boolean = { true })

Fiori Next Design privacy notice dialog.

FioriPrivacyNoticeDialog allow users to make choose to ask to grant permission for application It will present a dialog contains title, description and button which was used to ask permission according the passed-in settings.

The [FioriPrivacyNoticeTestTags](-fiori-privacy-notice-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | modifiers for the privacy notice layout |
| settings | [FioriPrivacyNoticeSettings](-fiori-privacy-notice-settings/index.md) that will be used for permission granting |
| onDismiss | Executes when the user tries to dismiss the Dialog by clicking outside or pressing the back button. This is not called when the dismiss button is clicked |
| onPositiveClick | Executes when user click the positive button. The dialog was dismissed at the same time and the system App Info screen will be presented for permission granting |
| onNegativeClick | Executes when user click the negative 'cancel' button. The dialog was dismissed at the same time. |
| colors | [FioriAlertDialogColors](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-colors/index.md) that will be used to determine the color of the privacy notice parts. See [FioriAlertDialogDefaults.colors](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-defaults/colors.md) to customize |
| textStyles | [FioriAlertDialogTextStyles](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-text-styles/index.md) that will be used to determine the text style of the privacy notice. See [FioriAlertDialogDefaults.textStyles](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-defaults/text-styles.md) to customize |
| styles | [FioriAlertDialogStyles](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-styles/index.md) that will be used to determine the style of the privacy notice. E,g, the padding, height. See [FioriAlertDialogDefaults.styles](../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-defaults/styles.md) to customize |
| onPositivePreClick | A callback that is invoked when the positive button is clicked, before the internal logic and the `onPositiveClick` event are executed. If this callback returns `false`, the subsequent internal logic and `onPositiveClick` event will be ignored. |
