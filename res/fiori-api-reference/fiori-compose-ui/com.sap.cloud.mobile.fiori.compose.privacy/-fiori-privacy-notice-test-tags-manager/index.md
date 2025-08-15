//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.privacy](../index.md)/[FioriPrivacyNoticeTestTagsManager](index.md)

# FioriPrivacyNoticeTestTagsManager

class [FioriPrivacyNoticeTestTagsManager](index.md)(val tags: [FioriPrivacyNoticeTestTags](../-fiori-privacy-notice-test-tags/index.md) = FioriPrivacyNoticeTestTags.Builder().build())

Manages the test tags for the [FioriPrivacyNotice](../-fiori-privacy-notice.md) and [FioriPrivacyNoticeDialog](../-fiori-privacy-notice-dialog.md).

This class provides a centralized way to access and manage the test tags associated with the [FioriPrivacyNotice](../-fiori-privacy-notice.md) and [FioriPrivacyNoticeDialog](../-fiori-privacy-notice-dialog.md). It is initialized with a default set of test tags, which can be customized as needed.

#### See also

| |
|---|
| [FioriPrivacyNoticeTestTags](../-fiori-privacy-notice-test-tags/index.md) |
| [FioriPrivacyNoticeTestTags.Builder](../-fiori-privacy-notice-test-tags/-builder/index.md) |
| [FioriPrivacyNoticeTestTagsManager](index.md) |

## Constructors

| | |
|---|---|
| [FioriPrivacyNoticeTestTagsManager](-fiori-privacy-notice-test-tags-manager.md) | [JVM]<br>constructor(tags: [FioriPrivacyNoticeTestTags](../-fiori-privacy-notice-test-tags/index.md) = FioriPrivacyNoticeTestTags.Builder().build())<br>Creates a [FioriPrivacyNoticeTestTagsManager](index.md) with the specified test tags. |

## Properties

| Name | Summary |
|---|---|
| [tags](tags.md) | [JVM]<br>val [tags](tags.md): [FioriPrivacyNoticeTestTags](../-fiori-privacy-notice-test-tags/index.md)<br>An instance of [FioriPrivacyNoticeTestTags](../-fiori-privacy-notice-test-tags/index.md) that holds the test tags for the Fiori privacy notice component. By default, it is initialized using the [FioriPrivacyNoticeTestTags.Builder](../-fiori-privacy-notice-test-tags/-builder/index.md). |
