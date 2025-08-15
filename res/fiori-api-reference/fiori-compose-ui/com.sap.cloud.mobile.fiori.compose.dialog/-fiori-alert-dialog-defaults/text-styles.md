//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.dialog](../index.md)/[FioriAlertDialogDefaults](index.md)/[textStyles](text-styles.md)

# textStyles

[JVM]\

@Composable

fun [textStyles](text-styles.md)(titleTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceHeadline6, descriptionTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody1.copy(
            lineHeight = 24.sp
        ), confirmButtonTextStyle: [FioriButtonFont](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-font/index.md) = FioriTextButtonDefault.font(), dismissButtonTextStyle: [FioriButtonFont](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-font/index.md) = FioriTextButtonDefault.font()): [FioriAlertDialogTextStyles](../-fiori-alert-dialog-text-styles/index.md)

Creates a [FioriAlertDialogTextStyles](../-fiori-alert-dialog-text-styles/index.md) that represents the different text style used in parts of the alert dialog

#### Parameters

JVM

| | |
|---|---|
| titleTextStyle | title text style |
| descriptionTextStyle | description text style |
| confirmButtonTextStyle | the confirm button text style of the alert dialog |
| dismissButtonTextStyle | the dismiss button text style of the alert dialog |
