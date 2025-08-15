//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.privacy](../index.md)/[FioriPrivacyNoticeDefaults](index.md)/[styles](styles.md)

# styles

[JVM]\

@Composable

fun [styles](styles.md)(logoHeight: Dp = 26.dp, logoWidth: Dp = 53.dp, buttonHeight: Dp = Dp.Unspecified, buttonPaddings: PaddingValues = PaddingValues(start = 16.dp, end = 16.dp), logoTopSpace: Dp = 48.dp, imageTopSpace: Dp = 8.dp, buttonTopSpace: Dp = (if (!isWindowSizeMediumOrExpanded()) 30.dp else 42.dp), imageHeight: Dp = 160.dp, imageWidth: Dp = 160.dp, titleHeight: Dp = 24.dp, titlePaddings: PaddingValues = PaddingValues(
            start = 24.dp,
            end = 24.dp
        ), descriptionHeight: Dp = Dp.Unspecified, descriptionPaddings: PaddingValues = PaddingValues(
            start = 24.dp,
            end = 24.dp
        ), titleTopSpace: Dp = 16.dp, descriptionTopSpace: Dp = 3.dp, maxContentWidth: Dp = 560.dp, paddingSize: Dp = getHorizontalPaddingBasedOnWindowWidthSize()): [FioriPrivacyNoticeStyles](../-fiori-privacy-notice-styles/index.md)

Creates a [FioriPrivacyNoticeStyles](../-fiori-privacy-notice-styles/index.md) that represents the different style like height, width and padding etc, used in parts of the privacy notice

#### Parameters

JVM

| | |
|---|---|
| logoHeight | logo height in privacy notice |
| logoWidth | logo width in privacy notice |
| buttonHeight | button height |
| buttonPaddings | button paddings |
| logoTopSpace | space height top of logo |
| imageTopSpace | space height top of image |
| buttonTopSpace | space height top of button |
| imageHeight | (Deprecated and Use default setting of [FioriIllustratedMessage](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message.md)) image height |
| imageWidth | (Deprecated and Use default setting of [FioriIllustratedMessage](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message.md)) image width |
| titleHeight | (Deprecated and Use default setting of [FioriIllustratedMessage](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message.md)) title height |
| titlePaddings | (Deprecated and Use default setting of [FioriIllustratedMessage](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message.md)) title paddings |
| descriptionHeight | (Deprecated and Use default setting of [FioriIllustratedMessage](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message.md)) description height |
| descriptionPaddings | (Deprecated and Use default setting of [FioriIllustratedMessage](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message.md)) description paddings |
| titleTopSpace | (Deprecated and Use default setting of [FioriIllustratedMessage](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message.md)) space height top of title |
| descriptionTopSpace | (Deprecated and Use default setting of [FioriIllustratedMessage](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message.md)) space height top of description |
| maxContentWidth | FioriIllustratedMessage width |
| paddingSize | This padding can be used as the left or right padding for any compose. |
