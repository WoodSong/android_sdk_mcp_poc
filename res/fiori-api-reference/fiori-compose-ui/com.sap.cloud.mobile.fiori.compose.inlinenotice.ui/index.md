//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.inlinenotice.ui](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [InlineNoticeColors](-inline-notice-colors/index.md) | [JVM]<br>@Stable<br>interface [InlineNoticeColors](-inline-notice-colors/index.md)<br>The colors used in [InlineNotice](-inline-notice.md). |
| [InlineNoticeDefaults](-inline-notice-defaults/index.md) | [JVM]<br>object [InlineNoticeDefaults](-inline-notice-defaults/index.md) |
| [InlineNoticeStyles](-inline-notice-styles/index.md) | [JVM]<br>@Stable<br>interface [InlineNoticeStyles](-inline-notice-styles/index.md)<br>The styles used in [InlineNotice](-inline-notice.md). |
| [InlineNoticeTestTags](-inline-notice-test-tags/index.md) | [JVM]<br>class [InlineNoticeTestTags](-inline-notice-test-tags/index.md) : [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)<br>The concrete class of [FioriBaseTestTags](../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for [InlineNotice](-inline-notice.md). |
| [InlineNoticeTestTagsManager](-inline-notice-test-tags-manager/index.md) | [JVM]<br>class [InlineNoticeTestTagsManager](-inline-notice-test-tags-manager/index.md)(val tags: [InlineNoticeTestTags](-inline-notice-test-tags/index.md) = InlineNoticeTestTags.Builder().build())<br>Manages the test tags for the [InlineNotice](-inline-notice.md). |
| [InlineNoticeTextStyles](-inline-notice-text-styles/index.md) | [JVM]<br>@Stable<br>interface [InlineNoticeTextStyles](-inline-notice-text-styles/index.md)<br>The styles used in [InlineNotice](-inline-notice.md). |

## Functions

| Name | Summary |
|---|---|
| [InlineAINoticePreview](-inline-a-i-notice-preview.md) | [JVM]<br>@Preview<br>@Composable<br>fun [InlineAINoticePreview](-inline-a-i-notice-preview.md)() |
| [InlineNotice](-inline-notice.md) | [JVM]<br>@Composable<br>fun [InlineNotice](-inline-notice.md)(modifier: Modifier = Modifier, icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_sap_icon_ai, contentDescription = null), text: String = stringResource(R.string.inline_notice_created_by_ai_verify), hyperlinkText: String = stringResource(R.string.inline_notice_learn_more), onHyperlinkClick: () -&gt; Unit = {}, enabled: Boolean = true, styles: [InlineNoticeStyles](-inline-notice-styles/index.md) = InlineNoticeDefaults.styles(), textStyles: [InlineNoticeTextStyles](-inline-notice-text-styles/index.md) = InlineNoticeDefaults.textStyles(), colors: [InlineNoticeColors](-inline-notice-colors/index.md) = InlineNoticeDefaults.colors())<br>An inline notice that includes an icon, a message, and a hyperlink. The hyperlink is clickable and can be focused. |
| [InlineNoticeIcon](-inline-notice-icon.md) | [JVM]<br>@Composable<br>fun [InlineNoticeIcon](-inline-notice-icon.md)(icon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(resId = R.drawable.ic_sap_icon_ai, contentDescription = null), styles: [InlineNoticeStyles](-inline-notice-styles/index.md) = InlineNoticeDefaults.styles(), colors: [InlineNoticeColors](-inline-notice-colors/index.md) = InlineNoticeDefaults.colors())<br>The ai icon used in [InlineNotice](-inline-notice.md). It is not focusable or clickable. |

## Properties

| Name | Summary |
|---|---|
| [LocalInlineNoticeTestTagsManager](-local-inline-notice-test-tags-manager.md) | [JVM]<br>val [LocalInlineNoticeTestTagsManager](-local-inline-notice-test-tags-manager.md): ProvidableCompositionLocal&lt;[InlineNoticeTestTagsManager](-inline-notice-test-tags-manager/index.md)&gt;<br>A composition local providing access to the [InlineNoticeTestTagsManager](-inline-notice-test-tags-manager/index.md). |
