//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.navigation.ui](index.md)/[SectionHeader](-section-header.md)

# SectionHeader

[JVM]\

@Composable

fun [SectionHeader](-section-header.md)(text: String, modifier: Modifier = Modifier, color: Color = FioriDrawerDefaults.colors().sectionHeaderTextColor().value, textStyle: TextStyle = FioriDrawerDefaults.textStyles().sectionHeaderTextStyle().value, styles: [FioriNavigationDrawerStyles](-fiori-navigation-drawer-styles/index.md) = FioriDrawerDefaults.styles())

An out of the box composable that is displayed to categorize different groups of NavigationDrawerItems.

The [FioriNavigationDrawerTestTags](-fiori-navigation-drawer-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| text | the text to display |
| modifier | optional Modifier |
| color | the Color to apply to the text |
| textStyle | the TextStyle to apply to the text |
| styles | includes the dimensional paddings to apply |
