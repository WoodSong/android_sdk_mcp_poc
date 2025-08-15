//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.privacy](../index.md)/[FioriPrivacyNoticeSettings](index.md)

# FioriPrivacyNoticeSettings

data class [FioriPrivacyNoticeSettings](index.md)(var type: [FioriPrivacyNoticeType](../-fiori-privacy-notice-type/index.md), var permission: String = type.permission ?: &quot;&quot;, var logoImgId: Int? = null, var logoImgDesc: String? = null, var logoImgContentScale: ContentScale = ContentScale.Crop, var title: String, var description: String? = null, var imgId: Int? = null, var imgDesc: String? = null, var buttonText: String? = null) : Parcelable

Class to represents the setting used by [FioriPrivacyNotice](../-fiori-privacy-notice.md)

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

## Constructors

| | |
|---|---|
| [FioriPrivacyNoticeSettings](-fiori-privacy-notice-settings.md) | [JVM]<br>constructor(type: [FioriPrivacyNoticeType](../-fiori-privacy-notice-type/index.md), permission: String = type.permission ?: &quot;&quot;, logoImgId: Int? = null, logoImgDesc: String? = null, logoImgContentScale: ContentScale = ContentScale.Crop, title: String, description: String? = null, imgId: Int? = null, imgDesc: String? = null, buttonText: String? = null) |

## Types

| Name | Summary |
|---|---|
| [CREATOR](-c-r-e-a-t-o-r/index.md) | [JVM]<br>object [CREATOR](-c-r-e-a-t-o-r/index.md) : Parcelable.Creator&lt;[FioriPrivacyNoticeSettings](index.md)&gt; |

## Functions

| Name | Summary |
|---|---|
| [describeContents](describe-contents.md) | [JVM]<br>open override fun [describeContents](describe-contents.md)(): Int |
| [writeToParcel](write-to-parcel.md) | [JVM]<br>open override fun [writeToParcel](write-to-parcel.md)(parcel: Parcel, flags: Int) |

## Properties

| Name | Summary |
|---|---|
| [buttonText](button-text.md) | [JVM]<br>var [buttonText](button-text.md): String? |
| [description](description.md) | [JVM]<br>var [description](description.md): String? |
| [imgDesc](img-desc.md) | [JVM]<br>var [imgDesc](img-desc.md): String? |
| [imgId](img-id.md) | [JVM]<br>var [imgId](img-id.md): Int? |
| [logoImgContentScale](logo-img-content-scale.md) | [JVM]<br>var [logoImgContentScale](logo-img-content-scale.md): ContentScale |
| [logoImgDesc](logo-img-desc.md) | [JVM]<br>var [logoImgDesc](logo-img-desc.md): String? |
| [logoImgId](logo-img-id.md) | [JVM]<br>var [logoImgId](logo-img-id.md): Int? |
| [permission](permission.md) | [JVM]<br>var [permission](permission.md): String |
| [title](title.md) | [JVM]<br>var [title](title.md): String |
| [type](type.md) | [JVM]<br>var [type](type.md): [FioriPrivacyNoticeType](../-fiori-privacy-notice-type/index.md) |
