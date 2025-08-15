//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.avatar.model](../index.md)/[FioriAvatarConstruct](index.md)

# FioriAvatarConstruct

data class [FioriAvatarConstruct](index.md)(val type: [FioriAvatarType](../-fiori-avatar-type/index.md) = FioriAvatarType.SINGLE, var avatarList: List&lt;[FioriAvatarData](../-fiori-avatar-data/index.md)&gt;, val hasBadge: Boolean = false, val avatarBadge: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val groupDisplayNumber: Int = 0, val size: Dp? = 40.dp, val hasBorder: Boolean = false, val borderColor: Color? = null, val backgroundColor: Color? = null, val shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md) = FioriAvatarShape.ROUNDEDCORNER, val labelType: [FioriAvatarLabelType](../-fiori-avatar-label-type/index.md) = FioriAvatarLabelType.TRAILINGLABEL, val labelOptionLayoutType: [FioriAvatarLabelLayoutType](../-fiori-avatar-label-layout-type/index.md)? = FioriAvatarLabelLayoutType.FULL, val labelValue: String? = null, val avatarGroupSemantic: String? = null, val contentDescriptionForText: String? = null) : Parcelable

Data class for the FioriAvatarConstruct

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

## Constructors

| | |
|---|---|
| [FioriAvatarConstruct](-fiori-avatar-construct.md) | [JVM]<br>constructor(avatar: [FioriAvatarData](../-fiori-avatar-data/index.md), backgroundColor: Color? = null, shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md) = FioriAvatarShape.CIRCLE, size: Dp? = null, contentDescriptionForText: String? = &quot;&quot;)<br>Create a [FioriAvatarData](../-fiori-avatar-data/index.md) for collection view.<br>constructor(parcel: Parcel)constructor(type: [FioriAvatarType](../-fiori-avatar-type/index.md) = FioriAvatarType.SINGLE, avatarList: List&lt;[FioriAvatarData](../-fiori-avatar-data/index.md)&gt;, hasBadge: Boolean = false, avatarBadge: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, groupDisplayNumber: Int = 0, size: Dp? = 40.dp, hasBorder: Boolean = false, borderColor: Color? = null, backgroundColor: Color? = null, shape: [FioriAvatarShape](../-fiori-avatar-shape/index.md) = FioriAvatarShape.ROUNDEDCORNER, labelType: [FioriAvatarLabelType](../-fiori-avatar-label-type/index.md) = FioriAvatarLabelType.TRAILINGLABEL, labelOptionLayoutType: [FioriAvatarLabelLayoutType](../-fiori-avatar-label-layout-type/index.md)? = FioriAvatarLabelLayoutType.FULL, labelValue: String? = null, avatarGroupSemantic: String? = null, contentDescriptionForText: String? = null) |

## Types

| Name | Summary |
|---|---|
| [CREATOR](-c-r-e-a-t-o-r/index.md) | [JVM]<br>object [CREATOR](-c-r-e-a-t-o-r/index.md) : Parcelable.Creator&lt;[FioriAvatarConstruct](index.md)&gt; |

## Functions

| Name | Summary |
|---|---|
| [describeContents](describe-contents.md) | [JVM]<br>open override fun [describeContents](describe-contents.md)(): Int |
| [writeToParcel](write-to-parcel.md) | [JVM]<br>open override fun [writeToParcel](write-to-parcel.md)(parcel: Parcel, flags: Int) |

## Properties

| Name | Summary |
|---|---|
| [avatarBadge](avatar-badge.md) | [JVM]<br>val [avatarBadge](avatar-badge.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [avatarGroupSemantic](avatar-group-semantic.md) | [JVM]<br>val [avatarGroupSemantic](avatar-group-semantic.md): String? = null |
| [avatarList](avatar-list.md) | [JVM]<br>var [avatarList](avatar-list.md): List&lt;[FioriAvatarData](../-fiori-avatar-data/index.md)&gt; |
| [backgroundColor](background-color.md) | [JVM]<br>val [backgroundColor](background-color.md): Color? = null |
| [borderColor](border-color.md) | [JVM]<br>val [borderColor](border-color.md): Color? = null |
| [contentDescriptionForText](content-description-for-text.md) | [JVM]<br>val [contentDescriptionForText](content-description-for-text.md): String? = null |
| [groupDisplayNumber](group-display-number.md) | [JVM]<br>val [groupDisplayNumber](group-display-number.md): Int = 0 |
| [hasBadge](has-badge.md) | [JVM]<br>val [hasBadge](has-badge.md): Boolean = false |
| [hasBorder](has-border.md) | [JVM]<br>val [hasBorder](has-border.md): Boolean = false |
| [labelOptionLayoutType](label-option-layout-type.md) | [JVM]<br>val [labelOptionLayoutType](label-option-layout-type.md): [FioriAvatarLabelLayoutType](../-fiori-avatar-label-layout-type/index.md)? |
| [labelType](label-type.md) | [JVM]<br>val [labelType](label-type.md): [FioriAvatarLabelType](../-fiori-avatar-label-type/index.md) |
| [labelValue](label-value.md) | [JVM]<br>val [labelValue](label-value.md): String? = null |
| [shape](shape.md) | [JVM]<br>val [shape](shape.md): [FioriAvatarShape](../-fiori-avatar-shape/index.md) |
| [size](size.md) | [JVM]<br>val [size](size.md): Dp? |
| [type](type.md) | [JVM]<br>val [type](type.md): [FioriAvatarType](../-fiori-avatar-type/index.md) |
