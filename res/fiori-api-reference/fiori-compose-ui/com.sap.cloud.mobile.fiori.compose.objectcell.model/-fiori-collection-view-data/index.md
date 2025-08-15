//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[FioriCollectionViewData](index.md)

# FioriCollectionViewData

class [FioriCollectionViewData](index.md)

#### Parameters

JVM

| | |
|---|---|
| avatarText | Text displayed in the avatar of collection view item |
| avatarIcon | Icon displayed in the avatar of collection view item |
| avatarImage | Image displayed in the avatar of collection view item |
| headline | Text displayed as headline below the avatar |
| subheadline | Text displayed as subheadline below the headline if headline exist |
| attribute | Text displayed as attribute below the subheadline if subheadline exist |
| attributeType | Attribute color is base on this , It support  Neutral, Positive, Critical, Negative |
| cellType | Collection view have two types, Contact and Object. The avatar layout and width of item will be different base on the type |
| backgroundColor | The background avatar color when avatar is icon or Text. |

## Constructors

| | |
|---|---|
| [FioriCollectionViewData](-fiori-collection-view-data.md) | [JVM]<br>constructor(avatarText: String, headline: String? = null, subheadline: String? = null, attribute: String? = null, attributeType: [AttributeType](../-attribute-type/index.md) = AttributeType.Neutral, backgroundColor: Color? = null, cellType: [CellType](../-cell-type/index.md) = CellType.CONTACT)constructor(avatarIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md), headline: String? = null, subheadline: String? = null, attribute: String? = null, attributeType: [AttributeType](../-attribute-type/index.md) = AttributeType.Neutral, backgroundColor: Color? = null, cellType: [CellType](../-cell-type/index.md) = CellType.OBJECT)constructor(avatarImage: [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md), headline: String? = null, subheadline: String? = null, attribute: String? = null, attributeType: [AttributeType](../-attribute-type/index.md) = AttributeType.Neutral, cellType: [CellType](../-cell-type/index.md) = CellType.OBJECT) |

## Types

| Name | Summary |
|---|---|
| [Builder](-builder/index.md) | [JVM]<br>class [Builder](-builder/index.md) |

## Properties

| Name | Summary |
|---|---|
| [attribute](attribute.md) | [JVM]<br>val [~~attribute~~](attribute.md): String? = null |
| [attributeType](attribute-type.md) | [JVM]<br>val [attributeType](attribute-type.md): [AttributeType](../-attribute-type/index.md) |
| [avatarIcon](avatar-icon.md) | [JVM]<br>val [avatarIcon](avatar-icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? |
| [avatarImage](avatar-image.md) | [JVM]<br>val [avatarImage](avatar-image.md): [FioriImage](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-image/index.md)? |
| [avatarText](avatar-text.md) | [JVM]<br>val [avatarText](avatar-text.md): String? |
| [backgroundColor](background-color.md) | [JVM]<br>val [backgroundColor](background-color.md): Color? = null |
| [cellType](cell-type.md) | [JVM]<br>var [cellType](cell-type.md): [CellType](../-cell-type/index.md) |
| [headline](headline.md) | [JVM]<br>val [headline](headline.md): String? = null |
| [statusInfo](status-info.md) | [JVM]<br>var [statusInfo](status-info.md): [FioriStatusInfoLabelDataInOC](../-fiori-status-info-label-data-in-o-c/index.md)? |
| [subheadline](subheadline.md) | [JVM]<br>val [subheadline](subheadline.md): String? = null |
