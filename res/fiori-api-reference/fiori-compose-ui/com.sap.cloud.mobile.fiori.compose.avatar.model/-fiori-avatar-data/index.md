//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.avatar.model](../index.md)/[FioriAvatarData](index.md)

# FioriAvatarData

data class [FioriAvatarData](index.md)(val type: [AvatarType](../-avatar-type/index.md), val image: [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md)?, val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)?, val color: Color?, val size: Dp?, val shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md), val text: String?, val textFontSize: TextUnit?, val textColor: Color?, val backgroundColor: Color?, var contentDescriptionForText: String?) : Parcelable

This function is used to create the Avatar data,  It support resource id,bmp,url to import the image,and also support text avatar

#### Parameters

JVM

| | |
|---|---|
| type | Image or Text for avatar |
| image | A [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md) to be displayed |
| icon | A [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) to be displayed |
| color | The color of image, allow to set it as null |
| size | This size is only working when FioriAvatarType set to Single. |
| shape | The shape of Avatar |
| text | Text avatar |
| textFontSize | The font size of text avatar |
| textColor | The text color of avatar |
| backgroundColor | The background color for the text avatar |
| contentDescriptionForText | The TalkBack description for an avatar when its type is text. |

## Constructors

| | |
|---|---|
| [FioriAvatarData](-fiori-avatar-data.md) | [JVM]<br>constructor(image: [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md), color: Color? = null, size: Dp? = null, shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md) = FioriAvatarShape.CIRCLE)<br>Create a [FioriAvatarData](index.md) object with [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md).<br>constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), color: Color? = null, size: Dp? = null, shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md) = FioriAvatarShape.CIRCLE)<br>Create a [FioriAvatarData](index.md) object with [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md).<br>constructor(text: String, textFontSize: TextUnit? = null, textColor: Color? = null, backgroundColor: Color? = null, size: Dp? = null, shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md) = FioriAvatarShape.ROUNDEDCORNER, contentDescriptionForText: String? = null)<br>Create a [FioriAvatarData](index.md) object with text.<br>constructor(type: [AvatarType](../-avatar-type/index.md), image: [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md)?, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)?, color: Color?, size: Dp?, shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md), text: String?, textFontSize: TextUnit?, textColor: Color?, backgroundColor: Color?, contentDescriptionForText: String?) |

## Types

| Name | Summary |
|---|---|
| [CREATOR](-c-r-e-a-t-o-r/index.md) | [JVM]<br>object [CREATOR](-c-r-e-a-t-o-r/index.md) : Parcelable.Creator&lt;[FioriAvatarData](index.md)&gt; |

## Functions

| Name | Summary |
|---|---|
| [describeContents](describe-contents.md) | [JVM]<br>open override fun [describeContents](describe-contents.md)(): Int |
| [writeToParcel](write-to-parcel.md) | [JVM]<br>open override fun [writeToParcel](write-to-parcel.md)(parcel: Parcel, flags: Int) |

## Properties

| Name | Summary |
|---|---|
| [backgroundColor](background-color.md) | [JVM]<br>val [backgroundColor](background-color.md): Color? |
| [color](color.md) | [JVM]<br>val [color](color.md): Color? |
| [contentDescriptionForText](content-description-for-text.md) | [JVM]<br>var [contentDescriptionForText](content-description-for-text.md): String? |
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? |
| [image](image.md) | [JVM]<br>val [image](image.md): [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md)? |
| [shape](shape.md) | [JVM]<br>val [shape](shape.md): [FioriAvatarShape](../-fiori-avatar-shape/index.md) |
| [size](size.md) | [JVM]<br>val [size](size.md): Dp? |
| [text](text.md) | [JVM]<br>val [text](text.md): String? |
| [textColor](text-color.md) | [JVM]<br>val [textColor](text-color.md): Color? |
| [textFontSize](text-font-size.md) | [JVM]<br>val [textFontSize](text-font-size.md): TextUnit? |
| [type](type.md) | [JVM]<br>val [type](type.md): [AvatarType](../-avatar-type/index.md) |
