//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.avatar.model](../index.md)/[FioriAvatarData](index.md)/[FioriAvatarData](-fiori-avatar-data.md)

# FioriAvatarData

[JVM]\
constructor(image: [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md), color: Color? = null, size: Dp? = null, shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md) = FioriAvatarShape.CIRCLE)

Create a [FioriAvatarData](index.md) object with [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md).

#### Parameters

JVM

| | |
|---|---|
| image | A [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md) to be displayed |
| color | The color of image, allow to set it as null |
| size | This size is only working when FioriAvatarType set to Single. |
| shape | The shape of Avatar |

[JVM]\
constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), color: Color? = null, size: Dp? = null, shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md) = FioriAvatarShape.CIRCLE)

Create a [FioriAvatarData](index.md) object with [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md).

#### Parameters

JVM

| | |
|---|---|
| icon | A [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) to be displayed |
| color | The color of image, allow to set it as null |
| size | This size is only working when FioriAvatarType set to Single. |
| shape | The shape of Avatar |

[JVM]\
constructor(text: String, textFontSize: TextUnit? = null, textColor: Color? = null, backgroundColor: Color? = null, size: Dp? = null, shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md) = FioriAvatarShape.ROUNDEDCORNER, contentDescriptionForText: String? = null)

Create a [FioriAvatarData](index.md) object with text.

#### Parameters

JVM

| | |
|---|---|
| text | Text avatar |
| textFontSize | The font size of text avatar |
| textColor | The text color of avatar |
| backgroundColor | The background color for the text avatar |
| size | This size is only working when FioriAvatarType set to Single. |
| shape | The shape for the text avatar |
| contentDescriptionForText | The TalkBack description for an avatar when its type is text. |

[JVM]\
constructor(type: [AvatarType](../-avatar-type/index.md), image: [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md)?, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)?, color: Color?, size: Dp?, shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md), text: String?, textFontSize: TextUnit?, textColor: Color?, backgroundColor: Color?, contentDescriptionForText: String?)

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
