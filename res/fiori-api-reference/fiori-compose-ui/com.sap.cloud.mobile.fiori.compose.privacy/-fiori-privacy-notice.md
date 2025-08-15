//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.privacy](index.md)/[FioriPrivacyNotice](-fiori-privacy-notice.md)

# FioriPrivacyNotice

[JVM]\

@Composable

fun [FioriPrivacyNotice](-fiori-privacy-notice.md)(modifier: Modifier = Modifier, type: [FioriPrivacyNoticeType](-fiori-privacy-notice-type/index.md), onResult: (Boolean) -&gt; Unit = {}, colors: [FioriPrivacyNoticeColors](-fiori-privacy-notice-colors/index.md) = FioriPrivacyNoticeDefaults.colors(), textStyles: [FioriPrivacyNoticeTextStyles](-fiori-privacy-notice-text-styles/index.md) = FioriPrivacyNoticeDefaults.textStyles(), styles: [FioriPrivacyNoticeStyles](-fiori-privacy-notice-styles/index.md) = FioriPrivacyNoticeDefaults.styles(), onButtonPreClick: () -&gt; Boolean = { true })

Fiori Next Design privacy notice.

FioriPrivacyNotice allow users to make choose to ask to grant permission for application It will present the logo, title, description, image and button which was used to ask permission according the passed-in type.

The [FioriPrivacyNoticeTestTags](-fiori-privacy-notice-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | modifiers for the privacy notice layout |
| type | [FioriPrivacyNoticeType](-fiori-privacy-notice-type/index.md) that will be used for permission granting |
| onResult | the callback to be called when the [FioriPrivacyNotice](-fiori-privacy-notice.md) got the permission grant result |
| colors | [FioriPrivacyNoticeColors](-fiori-privacy-notice-colors/index.md) that will be used to determine the color of the privacy notice parts. See [FioriPrivacyNoticeDefaults.colors](-fiori-privacy-notice-defaults/colors.md) to customize |
| textStyles | [FioriPrivacyNoticeTextStyles](-fiori-privacy-notice-text-styles/index.md) that will be used to determine the text style of the privacy notice. See [FioriPrivacyNoticeDefaults.textStyles](-fiori-privacy-notice-defaults/text-styles.md) to customize |
| styles | [FioriPrivacyNoticeStyles](-fiori-privacy-notice-styles/index.md) that will be used to determine the style of the privacy notice. E,g, the padding, height. See [FioriPrivacyNoticeDefaults.styles](-fiori-privacy-notice-defaults/styles.md) to customize |
| onButtonPreClick | A callback that is invoked when the next button is clicked, before the internal logic is executed. If this callback returns `false`, the subsequent internal logic will be ignored. |

[JVM]\

@Composable

fun [FioriPrivacyNotice](-fiori-privacy-notice.md)(modifier: Modifier = Modifier, settings: [FioriPrivacyNoticeSettings](-fiori-privacy-notice-settings/index.md), onResult: (Boolean) -&gt; Unit = {}, colors: [FioriPrivacyNoticeColors](-fiori-privacy-notice-colors/index.md) = FioriPrivacyNoticeDefaults.colors(), textStyles: [FioriPrivacyNoticeTextStyles](-fiori-privacy-notice-text-styles/index.md) = FioriPrivacyNoticeDefaults.textStyles(), styles: [FioriPrivacyNoticeStyles](-fiori-privacy-notice-styles/index.md) = FioriPrivacyNoticeDefaults.styles(), onButtonPreClick: () -&gt; Boolean = { true })

Fiori Next Design privacy notice.

FioriPrivacyNotice allow users to make choose to ask to grant permission for application It will present the logo, title, description, image and button which was used to ask permission according the passed-in settings.

The [FioriPrivacyNoticeTestTags](-fiori-privacy-notice-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | modifiers for the privacy notice layout |
| settings | [FioriPrivacyNoticeSettings](-fiori-privacy-notice-settings/index.md) that will be used for permission granting |
| onResult | the callback to be called when the [FioriPrivacyNotice](-fiori-privacy-notice.md) got the permission grant result. For [FioriPrivacyNoticeType.NOTIFICATIONS](-fiori-privacy-notice-type/-n-o-t-i-f-i-c-a-t-i-o-n-s/index.md), it always return true as the App setting will be opened for user and [FioriPrivacyNotice](-fiori-privacy-notice.md) will never know the real result. |
| colors | [FioriPrivacyNoticeColors](-fiori-privacy-notice-colors/index.md) that will be used to determine the color of the privacy notice parts. See [FioriPrivacyNoticeDefaults.colors](-fiori-privacy-notice-defaults/colors.md) to customize |
| textStyles | [FioriPrivacyNoticeTextStyles](-fiori-privacy-notice-text-styles/index.md) that will be used to determine the text style of the privacy notice. See [FioriPrivacyNoticeDefaults.textStyles](-fiori-privacy-notice-defaults/text-styles.md) to customize |
| styles | [FioriPrivacyNoticeStyles](-fiori-privacy-notice-styles/index.md) that will be used to determine the style of the privacy notice. E,g, the padding, height. See [FioriPrivacyNoticeDefaults.styles](-fiori-privacy-notice-defaults/styles.md) to customize |
| onButtonPreClick | A callback that is invoked when the next button is clicked, before the internal logic is executed. If this callback returns `false`, the subsequent internal logic will be ignored. |
