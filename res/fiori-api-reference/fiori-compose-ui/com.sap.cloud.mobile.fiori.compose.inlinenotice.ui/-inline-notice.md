//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.inlinenotice.ui](index.md)/[InlineNotice](-inline-notice.md)

# InlineNotice

[JVM]\

@Composable

fun [InlineNotice](-inline-notice.md)(modifier: Modifier = Modifier, icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_sap_icon_ai, contentDescription = null), text: String = stringResource(R.string.inline_notice_created_by_ai_verify), hyperlinkText: String = stringResource(R.string.inline_notice_learn_more), onHyperlinkClick: () -&gt; Unit = {}, enabled: Boolean = true, styles: [InlineNoticeStyles](-inline-notice-styles/index.md) = InlineNoticeDefaults.styles(), textStyles: [InlineNoticeTextStyles](-inline-notice-text-styles/index.md) = InlineNoticeDefaults.textStyles(), colors: [InlineNoticeColors](-inline-notice-colors/index.md) = InlineNoticeDefaults.colors())

An inline notice that includes an icon, a message, and a hyperlink. The hyperlink is clickable and can be focused.

The [InlineNoticeTestTags](-inline-notice-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | The modifier to apply to this layout. |
| icon | The icon to display in the notice. |
| text | The text to display in the notice. |
| hyperlinkText | The text to display as the hyperlink. |
| onHyperlinkClick | The action to perform when the hyperlink is clicked. |
| styles | The styles to apply to the notice. |
| textStyles | The text styles to apply to the notice. |
| colors | The colors to apply to the notice. |
