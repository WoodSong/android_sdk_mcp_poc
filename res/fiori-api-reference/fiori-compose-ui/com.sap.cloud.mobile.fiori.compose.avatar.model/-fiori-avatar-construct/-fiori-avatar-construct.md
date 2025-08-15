//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.avatar.model](../index.md)/[FioriAvatarConstruct](index.md)/[FioriAvatarConstruct](-fiori-avatar-construct.md)

# FioriAvatarConstruct

[JVM]\
constructor(avatar: [FioriAvatarData](../-fiori-avatar-data/index.md), backgroundColor: Color? = null, shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md) = FioriAvatarShape.CIRCLE, size: Dp? = null, contentDescriptionForText: String? = &quot;&quot;)

Create a [FioriAvatarData](../-fiori-avatar-data/index.md) for collection view.

#### Parameters

JVM

| | |
|---|---|
| avatar | avatar |
| backgroundColor | The background color for the text avatar |
| shape | The shape for the avatar |
| size | The size of avatar |
| contentDescriptionForText | The contentDescriptionForText of contentDescription |

[JVM]\
constructor(parcel: Parcel)

[JVM]\
constructor(type: [FioriAvatarType](../-fiori-avatar-type/index.md) = FioriAvatarType.SINGLE, avatarList: List&lt;[FioriAvatarData](../-fiori-avatar-data/index.md)&gt;, hasBadge: Boolean = false, avatarBadge: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, groupDisplayNumber: Int = 0, size: Dp? = 40.dp, hasBorder: Boolean = false, borderColor: Color? = null, backgroundColor: Color? = null, shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md) = FioriAvatarShape.ROUNDEDCORNER, labelType: [FioriAvatarLabelType](../-fiori-avatar-label-type/index.md) = FioriAvatarLabelType.TRAILINGLABEL, labelOptionLayoutType: [FioriAvatarLabelLayoutType](../-fiori-avatar-label-layout-type/index.md)? = FioriAvatarLabelLayoutType.FULL, labelValue: String? = null, avatarGroupSemantic: String? = null, contentDescriptionForText: String? = null)

#### Parameters

JVM

| | |
|---|---|
| type | FioriAvatar display types:Single Avatar,Double Avatars,Group Avatars |
| avatarList | List holder the FioriAvatar |
| hasBadge | Need to display badge or not |
| avatarBadge | Avatar Badge Data |
| groupDisplayNumber | The Number displayed in the last of Avatar group |
| size | This size represent whole avatar area when type is Single and Double.     size doesn't work when type choose Group.User usually no need to set size for single avatar in     avatarList as default single avatar size is set base on avatar type and this size. |
| hasBorder | Need to display border or not . |
| borderColor | The color of border |
| backgroundColor | The background color of Avatar area |
| shape | Avatar area shape. shape doesn't work when type choose Group. |
| labelType | Avatar group label type. |
| labelOptionLayoutType | The avatar group label wraps or ellipsis. |
| labelValue | Avatar group label's value. |
| avatarGroupSemantic | the talkback content of avatar group |
| contentDescriptionForText | the TalkBack description for an avatar when its type is text. |
