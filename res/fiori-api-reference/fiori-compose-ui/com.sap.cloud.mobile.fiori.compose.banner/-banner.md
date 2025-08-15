//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.banner](index.md)/[Banner](-banner.md)

# Banner

[JVM]\

@Composable

fun [Banner](-banner.md)(isShown: Boolean, text: String, modifier: Modifier = Modifier, isError: Boolean = false, openAnimationDuration: Int = 300, dismissAnimationDuration: Int = 300, styles: [BannerStyles](-banner-styles/index.md) = BannerDefaults.styles(), colors: [BannerColors](-banner-colors/index.md) = BannerDefaults.colors(), textStyles: [BannerTextStyles](-banner-text-styles/index.md) = BannerDefaults.textStyles(), iconResId: Int = if (isError) R.drawable.ic_sap_icon_status_circle_outlined else R.drawable.ic_sap_icon_background, iconContentDescription: String? = if (isError) stringResource(id = R.string.text_input_error_icon_desc) else null, avatarConstruct: [FioriAvatarConstruct](../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null, avatarComposable: @Composable() -&gt; Unit? = if (avatarConstruct != null &amp;&amp; avatarConstruct.avatarList.isNotEmpty()) {
        {
            BannerAvatar(
                avatarConstruct = avatarConstruct,
            )
        }
    } else null, bannerTextComposable: @Composable() -&gt; Unit = {
        BannerText(
            text = text,
            isError = isError,
            colors = colors,
            textStyles = textStyles
        )
    }, iconComposable: @Composable() -&gt; Unit? = if (iconResId != 0) {
        {
            BannerIcon(
                isError = isError,
                resId = iconResId,
                contentDescription = iconContentDescription,
                styles = styles,
                colors = colors
            )
        }
    } else null, primaryButtonText: String? = null, secondaryButtonText: String? = null, primaryButtonAction: () -&gt; Unit = {}, secondaryButtonAction: () -&gt; Unit = {}, primaryButtonComposable: @Composable() -&gt; Unit? = primaryButtonText?.let {
        {
            FioriTextButton(
                buttonContent = FioriButtonContent(title = it),
                onClick = primaryButtonAction
            )
        }
    }, secondaryButtonComposable: @Composable() -&gt; Unit? = secondaryButtonText?.let {
        {
            FioriTextButton(
                buttonContent = FioriButtonContent(title = it),
                onClick = secondaryButtonAction
            )
        }
    })

A banner with an optional avatar/icon, a mandatory text, and up to two buttons. The icon/avatar is displayed on the left side, followed by the text. The buttons are displayed on the right side. Note: If the banner is too wide to fit in the compact screen width, it will be displayed in two rows. Note: If both the icon and avatar are both provided, only the icon will be displayed.

The [FioriBannerTestTags](-fiori-banner-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| isShown | Boolean flag indicating whether the banner is visible. |
| text | The text to be displayed in the banner. |
| modifier | Modifier to be applied to the banner. |
| isError | Boolean flag indicating whether the banner represents an error state. |
| openAnimationDuration | Duration of the banner's visibility animation in milliseconds. |
| dismissAnimationDuration | Duration of the banner's closing animation in milliseconds. |
| styles | Styles to be applied to the banner. |
| colors | Colors to be applied to the banner. |
| textStyles | Text styles to be applied to the banner. |
| iconResId | The resource ID of the icon to be displayed in the banner. |
| iconContentDescription | The content description of the icon. |
| avatarConstruct | Optional avatar construct to be displayed in the banner. |
| avatarComposable | A composable function that returns the avatar to be displayed in the banner. |
| bannerTextComposable | A composable function that returns the text to be displayed in the banner. |
| iconComposable | A composable function that returns the icon to be displayed in the banner. |
| primaryButtonText | Optional text for the primary button. |
| secondaryButtonText | Optional text for the secondary button. |
| primaryButtonAction | Action to be performed when the primary button is clicked. |
| secondaryButtonAction | Action to be performed when the secondary button is clicked. |
| primaryButtonComposable | A composable function that returns the primary button to be displayed in the banner. |
| secondaryButtonComposable | A composable function that returns the secondary button to be displayed in the banner. |
