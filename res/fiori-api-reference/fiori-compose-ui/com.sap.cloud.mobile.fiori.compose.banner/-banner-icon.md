//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.banner](index.md)/[BannerIcon](-banner-icon.md)

# BannerIcon

[JVM]\

@Composable

fun [BannerIcon](-banner-icon.md)(isError: Boolean, resId: Int = if (isError) R.drawable.ic_sap_icon_status_circle_outlined else R.drawable.ic_sap_icon_background, contentDescription: String? = if (isError) stringResource(id = R.string.text_input_error_icon_desc) else null, styles: [BannerStyles](-banner-styles/index.md) = BannerDefaults.styles(), colors: [BannerColors](-banner-colors/index.md) = BannerDefaults.colors())

The icon used in the Banner, internally uses a [PainterBuilder](../com.sap.cloud.mobile.fiori.compose.common/-painter-builder/index.md) to draw the icon.

The [FioriBannerTestTags](-fiori-banner-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| isError | Boolean flag indicating whether the icon represents an error state. |
| resId | The resource ID of the icon to be displayed. |
| contentDescription | The content description of the icon. |
| styles | Styles to be applied to the icon. |
| colors | Colors to be applied to the icon. |
