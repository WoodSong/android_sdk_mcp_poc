//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../index.md)/[IconStackElement](index.md)

# IconStackElement

data class [IconStackElement](index.md)(val iconType: [IconStackType](../-icon-stack-type/index.md), val text: String? = null, val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null) : Parcelable

Represents an element in a stack of icons. This can either be a text element or an icon element.

#### Parameters

JVM

| | |
|---|---|
| iconType | defines the type of stack element: either [IconStackType.TEXT](../-icon-stack-type/-t-e-x-t/index.md) or [IconStackType.ICON](../-icon-stack-type/-i-c-o-n/index.md). |
| text | the optional text associated with the element, used when the iconType is [IconStackType.TEXT](../-icon-stack-type/-t-e-x-t/index.md). |
| icon | the optional icon associated with the element, used when the iconType is [IconStackType.ICON](../-icon-stack-type/-i-c-o-n/index.md). |

## Constructors

| | |
|---|---|
| [IconStackElement](-icon-stack-element.md) | [JVM]<br>constructor(text: String)constructor(icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md))constructor(iconType: [IconStackType](../-icon-stack-type/index.md), text: String? = null, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [iconType](icon-type.md) | [JVM]<br>val [iconType](icon-type.md): [IconStackType](../-icon-stack-type/index.md) |
| [text](text.md) | [JVM]<br>val [text](text.md): String? = null |
