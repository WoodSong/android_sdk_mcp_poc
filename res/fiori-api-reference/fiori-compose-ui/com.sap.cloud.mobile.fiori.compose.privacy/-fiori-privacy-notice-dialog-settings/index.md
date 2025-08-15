//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.privacy](../index.md)/[FioriPrivacyNoticeDialogSettings](index.md)

# FioriPrivacyNoticeDialogSettings

class [FioriPrivacyNoticeDialogSettings](index.md)(showDialog: Boolean = true, var type: [FioriPrivacyNoticeType](../-fiori-privacy-notice-type/index.md), var permission: String = type.permission ?: &quot;&quot;, var title: String? = null, var message: String? = null, var positiveButtonText: String? = null, var negativeButtonText: String? = null)

Class to represents the setting used by [FioriPrivacyNoticeDialog](../-fiori-privacy-notice-dialog.md)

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

## Constructors

| | |
|---|---|
| [FioriPrivacyNoticeDialogSettings](-fiori-privacy-notice-dialog-settings.md) | [JVM]<br>constructor(showDialog: Boolean = true, type: [FioriPrivacyNoticeType](../-fiori-privacy-notice-type/index.md), permission: String = type.permission ?: &quot;&quot;, title: String? = null, message: String? = null, positiveButtonText: String? = null, negativeButtonText: String? = null) |

## Properties

| Name | Summary |
|---|---|
| [message](message.md) | [JVM]<br>var [message](message.md): String? |
| [negativeButtonText](negative-button-text.md) | [JVM]<br>var [negativeButtonText](negative-button-text.md): String? |
| [permission](permission.md) | [JVM]<br>var [permission](permission.md): String |
| [positiveButtonText](positive-button-text.md) | [JVM]<br>var [positiveButtonText](positive-button-text.md): String? |
| [showDialog](show-dialog.md) | [JVM]<br>var [showDialog](show-dialog.md): Boolean |
| [title](title.md) | [JVM]<br>var [title](title.md): String? |
| [type](type.md) | [JVM]<br>var [type](type.md): [FioriPrivacyNoticeType](../-fiori-privacy-notice-type/index.md) |
