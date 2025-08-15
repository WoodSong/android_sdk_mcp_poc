//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.privacy](../index.md)/[FioriPrivacyNoticeDialogSettings](index.md)/[FioriPrivacyNoticeDialogSettings](-fiori-privacy-notice-dialog-settings.md)

# FioriPrivacyNoticeDialogSettings

[JVM]\
constructor(showDialog: Boolean = true, type: [FioriPrivacyNoticeType](../-fiori-privacy-notice-type/index.md), permission: String = type.permission ?: &quot;&quot;, title: String? = null, message: String? = null, positiveButtonText: String? = null, negativeButtonText: String? = null)

#### Parameters

JVM

| | |
|---|---|
| type | See [FioriPrivacyNoticeType](../-fiori-privacy-notice-type/index.md) |
| permission | a string value to represents the permission. See android.Manifest.permission. By default, it will use the permission in [FioriPrivacyNoticeType](../-fiori-privacy-notice-type/index.md). But, for [PrivacyNoticeType.NOTIFICATIONS](../-fiori-privacy-notice-type/-c-u-s-t-o-m/index.md), the passed-in permission was mandatory |
| title | optional title of dialog the [FioriPrivacyNoticeDialog](../-fiori-privacy-notice-dialog.md) |
| message | optional dialog message of the [FioriPrivacyNoticeDialog](../-fiori-privacy-notice-dialog.md) |
| positiveButtonText | the optional text for the positive button used by [FioriPrivacyNoticeDialog](../-fiori-privacy-notice-dialog.md) |
| negativeButtonText | the optional text for the negative button used by [FioriPrivacyNoticeDialog](../-fiori-privacy-notice-dialog.md) |
