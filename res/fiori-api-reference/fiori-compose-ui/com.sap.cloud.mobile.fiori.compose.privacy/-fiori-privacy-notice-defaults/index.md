//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.privacy](../index.md)/[FioriPrivacyNoticeDefaults](index.md)

# FioriPrivacyNoticeDefaults

[JVM]\
object [FioriPrivacyNoticeDefaults](index.md)

Object to hold defaults used by [FioriPrivacyNotice](../-fiori-privacy-notice.md)

## Functions

| Name | Summary |
|---|---|
| [colors](colors.md) | [JVM]<br>@Composable<br>fun [colors](colors.md)(titleColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, descriptionColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT2, buttonColor: [FioriButtonColor](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-color/index.md) = FioriFilledButtonDefault.color()): [FioriPrivacyNoticeColors](../-fiori-privacy-notice-colors/index.md)<br>Creates a [FioriPrivacyNoticeColors](../-fiori-privacy-notice-colors/index.md) that represents the different colors used in parts of the privacy notice |
| [styles](styles.md) | [JVM]<br>@Composable<br>fun [styles](styles.md)(logoHeight: Dp = 26.dp, logoWidth: Dp = 53.dp, buttonHeight: Dp = Dp.Unspecified, buttonPaddings: PaddingValues = PaddingValues(start = 16.dp, end = 16.dp), logoTopSpace: Dp = 48.dp, imageTopSpace: Dp = 8.dp, buttonTopSpace: Dp = (if (!isWindowSizeMediumOrExpanded()) 30.dp else 42.dp), imageHeight: Dp = 160.dp, imageWidth: Dp = 160.dp, titleHeight: Dp = 24.dp, titlePaddings: PaddingValues = PaddingValues(             start = 24.dp,             end = 24.dp         ), descriptionHeight: Dp = Dp.Unspecified, descriptionPaddings: PaddingValues = PaddingValues(             start = 24.dp,             end = 24.dp         ), titleTopSpace: Dp = 16.dp, descriptionTopSpace: Dp = 3.dp, maxContentWidth: Dp = 560.dp, paddingSize: Dp = getHorizontalPaddingBasedOnWindowWidthSize()): [FioriPrivacyNoticeStyles](../-fiori-privacy-notice-styles/index.md)<br>Creates a [FioriPrivacyNoticeStyles](../-fiori-privacy-notice-styles/index.md) that represents the different style like height, width and padding etc, used in parts of the privacy notice |
| [textStyles](text-styles.md) | [JVM]<br>@Composable<br>fun [textStyles](text-styles.md)(titleTextStyle: TextStyle = FioriTextStyleH6, descriptionTextStyle: TextStyle = FioriTextStyleBody2, buttonTextStyle: [FioriButtonFont](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-font/index.md) = FioriFilledButtonDefault.font()): [FioriPrivacyNoticeTextStyles](../-fiori-privacy-notice-text-styles/index.md)<br>Creates a [FioriPrivacyNoticeTextStyles](../-fiori-privacy-notice-text-styles/index.md) that represents the different text style used in parts of the privacy notice |
