//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](../index.md)/[FioriHeaderDefaults](index.md)/[styles](styles.md)

# styles

[JVM]\

@Composable

fun [styles](styles.md)(headerContainerPaddings: PaddingValues = PaddingValues(
            vertical = 14.dp,
            horizontal = getHorizontalPaddingBasedOnWindowWidthSize()
        ), iconButtonHeaderContainerPaddings: PaddingValues = PaddingValues(
            start = getHorizontalPaddingBasedOnWindowWidthSize(),
            top = 12.dp,
            end = 16.dp,
            bottom = getHorizontalPaddingBasedOnWindowWidthSize()
        ), textButtonHeaderContainerPaddings: PaddingValues = PaddingValues(
            start =  getHorizontalPaddingBasedOnWindowWidthSize(),
            top = 6.dp,
            end = 8.dp,
            bottom = 6.dp
        ), textButtonStyles: [FioriTextButtonStyles](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-styles/index.md) = FioriTextButtonDefault.styles(), iconButtonStyles: [FioriStandardIconButtonStyles](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-standard-icon-button-styles/index.md) = FioriStandardIconButtonDefaults.styles(), textButtonEnabled: Boolean = true, iconButtonEnabled: Boolean = true): [FioriHeaderStyles](../-fiori-header-styles/index.md)
