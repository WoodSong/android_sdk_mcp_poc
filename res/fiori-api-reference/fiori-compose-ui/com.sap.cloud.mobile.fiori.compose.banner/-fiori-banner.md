//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.banner](index.md)/[FioriBanner](-fiori-banner.md)

# FioriBanner

[JVM]\

@Composable

fun [FioriBanner](-fiori-banner.md)(isShown: Boolean, text: String, modifier: Modifier = Modifier, isError: Boolean = false, iconResId: Int = R.drawable.ic_sap_icon_background, errorIconResourceId: Int = R.drawable.ic_sap_icon_status_circle_outlined, avatarConstruct: [FioriAvatarConstruct](../com.sap.cloud.mobile.fiori.compose.avatar.model/-fiori-avatar-construct/index.md)? = null, openAnimationDuration: Int = 300, dismissAnimationDuration: Int = 300, primaryButtonText: String? = null, secondaryButtonText: String? = null, primaryButtonAction: () -&gt; Unit = {}, secondaryButtonAction: () -&gt; Unit = {}, styles: [BannerStyles](-banner-styles/index.md) = BannerDefaults.styles(), colors: [BannerColors](-banner-colors/index.md) = BannerDefaults.colors(), textStyles: [BannerTextStyles](-banner-text-styles/index.md) = BannerDefaults.textStyles())

A Fiori banner with an optional avatar/icon, a mandatory text, and up to two buttons. The icon/avatar is displayed on the left side, followed by the text. The buttons are displayed on the right side. Note: If the banner is too wide to fit in the compact screen width, it will be displayed in two rows. Note: If both the icon and avatar are provided, the icon will be displayed.

The [FioriBannerTestTags](-fiori-banner-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| isShown | Boolean flag indicating whether the banner is visible. |
| text | The text to be displayed in the banner. |
| modifier | Modifier to be applied to the banner. |
| isError | Boolean flag indicating whether the banner represents an error state. |
| iconResId | The resource ID of the icon to be displayed in the banner. |
| errorIconResourceId | The resource ID of the error icon to be displayed in the banner. |
| avatarConstruct | Optional avatar construct to be displayed in the banner. |
| openAnimationDuration | Duration of the banner's visibility animation in milliseconds. |
| dismissAnimationDuration | Duration of the banner's closing animation in milliseconds. |
| primaryButtonText | Optional text for the primary button. |
| secondaryButtonText | Optional text for the secondary button. |
| primaryButtonAction | Action to be performed when the primary button is clicked. |
| secondaryButtonAction | Action to be performed when the secondary button is clicked. |
| styles | Styles to be applied to the banner. |
| colors | Colors to be applied to the banner. |
| textStyles | Text styles to be applied to the banner. |
