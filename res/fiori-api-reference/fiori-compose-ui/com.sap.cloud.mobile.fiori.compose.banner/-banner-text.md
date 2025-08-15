//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.banner](index.md)/[BannerText](-banner-text.md)

# BannerText

[JVM]\

@Composable

fun [BannerText](-banner-text.md)(text: String, isError: Boolean, colors: [BannerColors](-banner-colors/index.md) = BannerDefaults.colors(), textStyles: [BannerTextStyles](-banner-text-styles/index.md) = BannerDefaults.textStyles())

The text used in the Banner.

The [FioriBannerTestTags](-fiori-banner-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| text | The text to be displayed. |
| isError | Boolean flag indicating whether the text represents an error state. |
| colors | Colors to be applied to the text, if isError is true, the error color will be used |
| textStyles | Styles to be applied to the text. |
