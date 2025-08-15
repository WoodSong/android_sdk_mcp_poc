//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](index.md)/[FioriHeader](-fiori-header.md)

# FioriHeader

[JVM]\

@Composable

fun [FioriHeader](-fiori-header.md)(text: String, modifier: Modifier = Modifier, isInCard: Boolean = false, textButton: [FioriButtonContent](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md)? = null, iconButton: [FioriIcon](-fiori-icon/index.md)? = null, onClick: () -&gt; Unit = {}, colors: [FioriHeaderColors](-fiori-header-colors/index.md) = FioriHeaderDefaults.colors(isDarkMode = isSystemInDarkTheme()), typography: [FioriHeaderTypography](-fiori-header-typography/index.md) = FioriHeaderDefaults.headerTypography(isInCard = isInCard))

Fiori Section Header

#### Parameters

JVM

| | |
|---|---|
| text | : String value for the header text. |
| isInCard | : Boolean, whether the header is used in a Mobile Card. |
| textButton | : optional [FioriButtonContent](../com.sap.cloud.mobile.fiori.compose.button.model/-fiori-button-content/index.md), defining a text button to the right of the header text. Not available if isInCard is true. |
| iconButton | : optional [FioriIcon](-fiori-icon/index.md), defining an icon button to the right of the header text. Not available if isInCard is true. |
| onClick | : called when the text button or icon button is clicked. |
| colors | : [FioriHeaderColors](-fiori-header-colors/index.md) defining the colors used in the header. |
| typography | : [FioriHeaderTypography](-fiori-header-typography/index.md) defining the text styles of the header text. |
| modifier | : a Modifier object. |
