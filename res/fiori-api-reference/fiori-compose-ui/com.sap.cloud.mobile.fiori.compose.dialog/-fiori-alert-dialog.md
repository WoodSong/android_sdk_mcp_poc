//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.dialog](index.md)/[FioriAlertDialog](-fiori-alert-dialog.md)

# FioriAlertDialog

[JVM]\

@Composable

fun [FioriAlertDialog](-fiori-alert-dialog.md)(modifier: Modifier = Modifier, title: String? = null, text: @Composable() -&gt; Unit? = null, confirmButtonText: String? = null, dismissButtonText: String? = null, onConfirmButtonClick: () -&gt; Unit = {}, onDismissButtonClick: () -&gt; Unit = {}, onDismissRequest: () -&gt; Unit = {}, colors: [FioriAlertDialogColors](-fiori-alert-dialog-colors/index.md) = FioriAlertDialogDefaults.colors(), textStyles: [FioriAlertDialogTextStyles](-fiori-alert-dialog-text-styles/index.md) = FioriAlertDialogDefaults.textStyles(), styles: [FioriAlertDialogStyles](-fiori-alert-dialog-styles/index.md) = FioriAlertDialogDefaults.styles(), icon: @Composable() -&gt; Unit? = null, shape: Shape = MaterialTheme.shapes.medium, containerColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS1, titleContentColor: Color = colors.titleColor().value, textContentColor: Color = colors.descriptionColor().value, iconContentColor: Color = AlertDialogDefaults.iconContentColor, tonalElevation: Dp = AlertDialogDefaults.TonalElevation, properties: DialogProperties = DialogProperties())

Fiori Alert dialog. Alert dialogs interrupt users with urgent information, details, or actions.

The [FioriAlertDialogTestTags](-fiori-alert-dialog-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the FioriAlertDialog. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier to be applied to the layout of the dialog. |
| title | title of the alert dialog. Nothing will be presented as title if it was empty or null. |
| text | The text which presents the details regarding the Dialog's purpose. |
| confirmButtonText | text of confirm button. The button will not be presented if the text was empty or null. |
| dismissButtonText | text of dismiss button. The button will not be presented if the text was empty or null. |
| onConfirmButtonClick | Executes when user click the confirm button. |
| onDismissButtonClick | Executes when user click the dismiss button. |
| onDismissRequest | Executes when the user tries to dismiss the Dialog by clicking outside or pressing the back button. This is not called when the dismiss button is clicked. SeeAlertDialog |
| colors | [FioriAlertDialogColors](-fiori-alert-dialog-colors/index.md) that will be used to determine the color of the privacy notice parts. See [FioriAlertDialogDefaults.colors](-fiori-alert-dialog-defaults/colors.md) to customize |
| textStyles | [FioriAlertDialogTextStyles](-fiori-alert-dialog-text-styles/index.md) that will be used to determine the text style of the privacy notice. See [FioriAlertDialogDefaults.textStyles](-fiori-alert-dialog-defaults/text-styles.md) to customize |
| styles | [FioriAlertDialogStyles](-fiori-alert-dialog-styles/index.md) that will be used to determine the style of the privacy notice. E,g, the padding, height. See [FioriAlertDialogDefaults.styles](-fiori-alert-dialog-defaults/styles.md) to customize |
| icon | optional icon that will appear above the title or above the text, in case a title was not provided. See AlertDialog |
| shape | Defines the Dialog's shape. See AlertDialog |
| containerColor | The container color of the dialog. See AlertDialog. The default color was MaterialTheme.fioriHorizonAttributes.SapFioriColorS1. |
| titleContentColor | the content color used for the title. See AlertDialog. The default color was MaterialTheme.fioriHorizonAttributes.SapFioriColorT1 which was declared in [FioriAlertDialogDefaults.colors()](-fiori-alert-dialog-defaults/index.md). |
| textContentColor | the content color used for the text. See AlertDialog. The default color was MaterialTheme.fioriHorizonAttributes.SapFioriColorT1 which was declared in [FioriAlertDialogDefaults.colors()](-fiori-alert-dialog-defaults/index.md). |
| iconContentColor | the content color used for the icon. See AlertDialog. |
| tonalElevation | See AlertDialog. |
| properties | Typically platform specific properties to further configure the dialog. See AlertDialog |

[JVM]\

@Composable

fun [FioriAlertDialog](-fiori-alert-dialog.md)(modifier: Modifier = Modifier, title: String? = null, text: String? = null, confirmButtonText: String? = null, dismissButtonText: String? = null, onConfirmButtonClick: () -&gt; Unit = {}, onDismissButtonClick: () -&gt; Unit = {}, onDismissRequest: () -&gt; Unit = {}, colors: [FioriAlertDialogColors](-fiori-alert-dialog-colors/index.md) = FioriAlertDialogDefaults.colors(), textStyles: [FioriAlertDialogTextStyles](-fiori-alert-dialog-text-styles/index.md) = FioriAlertDialogDefaults.textStyles(), styles: [FioriAlertDialogStyles](-fiori-alert-dialog-styles/index.md) = FioriAlertDialogDefaults.styles(), icon: @Composable() -&gt; Unit? = null, shape: Shape = MaterialTheme.shapes.medium, containerColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS1, titleContentColor: Color = colors.titleColor().value, textContentColor: Color = colors.descriptionColor().value, iconContentColor: Color = AlertDialogDefaults.iconContentColor, tonalElevation: Dp = AlertDialogDefaults.TonalElevation, properties: DialogProperties = DialogProperties(), onConfirmButtonEnabled: Boolean = true, onDismissButtonEnabled: Boolean = true)

Fiori Alert dialog. Alert dialogs interrupt users with urgent information, details, or actions.

The [FioriAlertDialogTestTags](-fiori-alert-dialog-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the FioriAlertDialog. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier to be applied to the layout of the dialog. |
| title | title of the alert dialog. Nothing will be presented as title if it was empty or null. |
| text | description text of the alert dialog. Nothing will be presented if it was empty or null. |
| confirmButtonText | text of confirm button. The button will not be presented if the text was empty or null. |
| dismissButtonText | text of dismiss button. The button will not be presented if the text was empty or null. |
| onConfirmButtonClick | Executes when user click the confirm button. |
| onDismissButtonClick | Executes when user click the dismiss button. |
| onDismissRequest | Executes when the user tries to dismiss the Dialog by clicking outside or pressing the back button. This is not called when the dismiss button is clicked. SeeAlertDialog |
| colors | [FioriAlertDialogColors](-fiori-alert-dialog-colors/index.md) that will be used to determine the color of the privacy notice parts. See [FioriAlertDialogDefaults.colors](-fiori-alert-dialog-defaults/colors.md) to customize |
| textStyles | [FioriAlertDialogTextStyles](-fiori-alert-dialog-text-styles/index.md) that will be used to determine the text style of the privacy notice. See [FioriAlertDialogDefaults.textStyles](-fiori-alert-dialog-defaults/text-styles.md) to customize |
| styles | [FioriAlertDialogStyles](-fiori-alert-dialog-styles/index.md) that will be used to determine the style of the privacy notice. E,g, the padding, height. See [FioriAlertDialogDefaults.styles](-fiori-alert-dialog-defaults/styles.md) to customize |
| icon | optional icon that will appear above the title or above the text, in case a title was not provided. See AlertDialog |
| shape | Defines the Dialog's shape. See AlertDialog |
| containerColor | The container color of the dialog. See AlertDialog. The default color was MaterialTheme.fioriHorizonAttributes.SapFioriColorS1. |
| titleContentColor | the content color used for the title. See AlertDialog. The default color was MaterialTheme.fioriHorizonAttributes.SapFioriColorT1 which was declared in [FioriAlertDialogDefaults.colors()](-fiori-alert-dialog-defaults/index.md). |
| textContentColor | the content color used for the text. See AlertDialog. The default color was MaterialTheme.fioriHorizonAttributes.SapFioriColorT1 which was declared in [FioriAlertDialogDefaults.colors()](-fiori-alert-dialog-defaults/index.md). |
| iconContentColor | the content color used for the icon. See AlertDialog. |
| tonalElevation | See AlertDialog. |
| properties | Typically platform specific properties to further configure the dialog. See AlertDialog |
| onConfirmButtonEnabled | Boolean to enable or disable the confirm button. The default value is true. |
| onDismissButtonEnabled | Boolean to enable or disable the dismiss button. The default value is true. |
