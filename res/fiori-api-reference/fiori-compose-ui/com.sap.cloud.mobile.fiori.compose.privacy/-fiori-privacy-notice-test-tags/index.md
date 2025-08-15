//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.privacy](../index.md)/[FioriPrivacyNoticeTestTags](index.md)

# FioriPrivacyNoticeTestTags

class [FioriPrivacyNoticeTestTags](index.md) : [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md)

The concrete class of [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) to represents the test tags for [FioriPrivacyNotice](../-fiori-privacy-notice.md) and [FioriPrivacyNoticeDialog](../-fiori-privacy-notice-dialog.md).

You can use the test tag values to retrieve the associated semantic node with `composeTestRule.onNodeWithTag`. The method [isUseUnmergedTree](-companion/is-use-unmerged-tree.md) provides the value for the `useUnmergedTree` property. For example,

```kotlin
// Find the Label semantics Node with both of the following two ways
composeTestRule.onNodeWithTag(FioriTextFieldTestTags.TAG_LABEL,
useUnmergedTree = FioriTextFieldTestTags.isUseUnmergedTree(FioriTextFieldTestTags::labelTag))

// It is recommended to use this way to find the node with the test tag when you haven’t customized the test tag and are unfamiliar with the naming convention.
val tags = FioriPrivacyNoticeTestTags.Builder().build()
composeTestRule.onNodeWithTag(tags.logoTag,
useUnmergedTree = FioriPrivacyNoticeTestTags.isUseUnmergedTree(FioriTextFieldTestTags::logoTag))
```

If you are using a drawable resource for an icon or image display, the drawable resource ID can be found using the property [DrawableId](../../com.sap.cloud.mobile.fiori.compose.common/-drawable-id.md) in the configuration of the semantic node identified by the related test tag. For example,

```kotlin
fun SemanticsNodeInteraction.assertDrawableIdEquals(
    drawableResId: Int
): SemanticsNodeInteraction = assert(hasDrawableIdExactly(drawableResId))

fun hasDrawableIdExactly(drawableResId: Int): SemanticsMatcher {
    return SemanticsMatcher("miss the expected drawableId exactly $drawableResId") { node ->
        val actualDrawableId = node.config.getOrNull(DrawableId)
        actualDrawableId == drawableResId
    }
}

composeTestRule.onNodeWithTag(TAG_LOGO, isUseUnmergedTree(FioriPrivacyNoticeTestTags::logoTag))
.assertDrawableIdEquals(R.drawable.ic_sap_icon_accept)
```

The default instance of [FioriPrivacyNoticeTestTags](index.md) was managed by [FioriPrivacyNoticeTestTagsManager](../-fiori-privacy-notice-test-tags-manager/index.md) via the Composition Local context. You can provide the newly created tags, [FioriPrivacyNoticeTestTags](index.md), to the Composition Local context [LocalFioriPrivacyNoticeTestTagsManager](../-local-fiori-privacy-notice-test-tags-manager.md) For example,

```kotlin
val newTags = FioriPrivacyNoticeTestTags.Builder().set(FioriPrivacyNoticeTestTags::identifier, "my_case").build()
CompositionLocalProvider(LocalFioriPrivacyNoticeTestTagsManager provides FioriPrivacyNoticeTestTagsManager(newTags)) {
  // Composable Fiori Privacy Notice content here
}
```

#### See also

| |
|---|
| [FioriBaseTestTags](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/index.md) |
| [FioriPrivacyNoticeTestTagsManager](../-fiori-privacy-notice-test-tags-manager/index.md) |
| [LocalFioriPrivacyNoticeTestTagsManager](../-local-fiori-privacy-notice-test-tags-manager.md) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) : [FioriTestTagsBuilder](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-test-tags-builder/index.md)&lt;[FioriPrivacyNoticeTestTags](index.md)&gt; <br>Builder class for constructing [FioriPrivacyNoticeTestTags](index.md) instances. |
| [Companion](-companion/index.md) | [JVM]<br>object [Companion](-companion/index.md) |

## Properties

| Name | Summary |
|---|---|
| [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md) | [JVM]<br>open val [identifier](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-base-test-tags/identifier.md): String? = null<br>An optional identifier used as a prefix, followed by an underscore, to be added to each property value to ensure uniqueness across instances. The default value is null. |
| [illustratedMessageTags](illustrated-message-tags.md) | [JVM]<br>val [illustratedMessageTags](illustrated-message-tags.md): [FioriIllustratedMessageTestTags](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message-test-tags/index.md)<br>the [FioriIllustratedMessageTestTags](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message-test-tags/index.md) used for a [FioriIllustratedMessage](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message.md) in [FioriPrivacyNotice](../-fiori-privacy-notice.md). The default identifier was [ID_ILL_MSG](-companion/-i-d_-i-l-l_-m-s-g.md) for this [FioriIllustratedMessageTestTags](../../com.sap.cloud.mobile.fiori.compose.illustratedmessage.ui/-fiori-illustrated-message-test-tags/index.md). |
| [logoTag](logo-tag.md) | [JVM]<br>val [logoTag](logo-tag.md): String<br>the test tag for an Image component that represents the logo image for [FioriPrivacyNotice](../-fiori-privacy-notice.md). The default value is [TAG_LOGO](-companion/-t-a-g_-l-o-g-o.md) |
| [nextButtonTags](next-button-tags.md) | [JVM]<br>val [nextButtonTags](next-button-tags.md): [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md)<br>a [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md) used for a fiori button for [FioriPrivacyNotice](../-fiori-privacy-notice.md) as the next button. The default identifier was [ID_NEXT_BTN](-companion/-i-d_-n-e-x-t_-b-t-n.md) for this [FioriButtonTestTags](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-test-tags/index.md). |
| [noticeDialogTags](notice-dialog-tags.md) | [JVM]<br>val [noticeDialogTags](notice-dialog-tags.md): [FioriAlertDialogTestTags](../../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-test-tags/index.md)<br>a [FioriAlertDialogTestTags](../../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-test-tags/index.md) used for a FioriAlertDialog in [FioriPrivacyNoticeDialog](../-fiori-privacy-notice-dialog.md). The default identifier was [ID_NOTICE_DIALOG](-companion/-i-d_-n-o-t-i-c-e_-d-i-a-l-o-g.md) for this [FioriAlertDialogTestTags](../../com.sap.cloud.mobile.fiori.compose.dialog/-fiori-alert-dialog-test-tags/index.md). |
