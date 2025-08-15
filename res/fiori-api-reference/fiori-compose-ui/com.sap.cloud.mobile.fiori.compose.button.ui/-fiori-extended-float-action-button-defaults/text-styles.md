//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.button.ui](../index.md)/[FioriExtendedFloatActionButtonDefaults](index.md)/[textStyles](text-styles.md)

# textStyles

[JVM]\

@Composable

fun [textStyles](text-styles.md)(labelTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2, tooltipTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1.copy(
            fontSize = 12.sp
        )): [FioriExtendedFABTextStyles](../-fiori-extended-f-a-b-text-styles/index.md)

A composable function that provides custom text styles for a Fiori Floating Action Button (FAB).

#### Return

An instance of [FioriExtendedFABTextStyles](../-fiori-extended-f-a-b-text-styles/index.md) that contains the provided text styles.

#### Parameters

JVM

| | |
|---|---|
| labelTextStyle | The text style to be applied to the label of the Fiori FAB. Defaults to `MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle2`. |
| tooltipTextStyle | The text style to be applied to the tooltip of the Fiori FAB. Defaults to `MaterialTheme.fioriHorizonAttributes.textAppearanceSubtitle1`. |
