//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](index.md)/[getOpaqueColorFromPartiallyTransparentColor](get-opaque-color-from-partially-transparent-color.md)

# getOpaqueColorFromPartiallyTransparentColor

[JVM]\

@Composable

fun [getOpaqueColorFromPartiallyTransparentColor](get-opaque-color-from-partially-transparent-color.md)(color: Color): Color

Used when a color with an alpha value is rendered transparent and the requirement is to have an opaque color. It takes the theme's surface color and the alpha of the color passed into the account to return the appropriate color, which will be opaque.
