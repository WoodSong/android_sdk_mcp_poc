//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](index.md)/[NameText](-name-text.md)

# NameText

[JVM]\

@Composable

fun [NameText](-name-text.md)(text: String, modifier: Modifier = Modifier, textStyle: TextStyle = FioriDrawerDefaults
        .textStyles()
        .nameLabelTextStyle().value, color: Color = FioriDrawerDefaults.colors().nameTextColor().value, styles: [FioriNavigationDrawerStyles](-fiori-navigation-drawer-styles/index.md) = FioriDrawerDefaults.styles())

An out of the box composable that is displayed in the Profile Header.

The [FioriNavigationDrawerTestTags](-fiori-navigation-drawer-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| text | the text to display |
| modifier | optional Modifier |
| textStyle | the TextStyle to apply to the text |
| color | the Color to apply to the text |
| styles | the dimensional styling to apply |
