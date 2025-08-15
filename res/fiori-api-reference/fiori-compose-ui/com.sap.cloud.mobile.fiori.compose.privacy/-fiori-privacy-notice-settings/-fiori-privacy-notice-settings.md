//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.privacy](../index.md)/[FioriPrivacyNoticeSettings](index.md)/[FioriPrivacyNoticeSettings](-fiori-privacy-notice-settings.md)

# FioriPrivacyNoticeSettings

[JVM]\
constructor(type: [FioriPrivacyNoticeType](../-fiori-privacy-notice-type/index.md), permission: String = type.permission ?: &quot;&quot;, logoImgId: Int? = null, logoImgDesc: String? = null, logoImgContentScale: ContentScale = ContentScale.Crop, title: String, description: String? = null, imgId: Int? = null, imgDesc: String? = null, buttonText: String? = null)

#### Parameters

JVM

| | |
|---|---|
| type | type of Privacy notice. See [FioriPrivacyNoticeType](../-fiori-privacy-notice-type/index.md) |
| permission | a string value to represents the permission. See android.Manifest.permission. By default, it will use the permission in [FioriPrivacyNoticeType](../-fiori-privacy-notice-type/index.md). But, for [PrivacyNoticeType.NOTIFICATIONS](../-fiori-privacy-notice-type/-c-u-s-t-o-m/index.md), the passed-in permission was mandatory |
| logoImgId | the optional resource id of the logo image used by [FioriPrivacyNotice](../-fiori-privacy-notice.md) |
| logoImgDesc | the optional content description for logo image |
| logoImgContentScale | the ContentScale used for logo image with Image |
| title | title of the [FioriPrivacyNotice](../-fiori-privacy-notice.md) |
| description | optional description of the [FioriPrivacyNotice](../-fiori-privacy-notice.md) |
| imgId | the optional resource id of the image used by [FioriPrivacyNotice](../-fiori-privacy-notice.md) |
| imgDesc | the optional description for above image. It will be used as content description for accessibility |
| buttonText | the text for the button used by [FioriPrivacyNotice](../-fiori-privacy-notice.md) |
