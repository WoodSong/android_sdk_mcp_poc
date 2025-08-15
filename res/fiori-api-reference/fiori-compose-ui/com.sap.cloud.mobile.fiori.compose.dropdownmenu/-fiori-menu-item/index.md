//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.dropdownmenu](../index.md)/[FioriMenuItem](index.md)

# FioriMenuItem

data class [FioriMenuItem](index.md)(val text: String, val enabled: Boolean = true, val leadingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val trailingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, val trailingText: String? = null) : Parcelable

Menu Item as described by Material3. https://m3.material.io/components/menus/specs

#### Parameters

JVM

| | |
|---|---|
| text | The text to display. |
| enabled | True if this item should be enabled, false otherwise. |
| leadingIcon | A [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) to be displayed at the start of the text. |
| trailingIcon | A [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) to be displayed at the end of the menu item. |
| trailingText | Text to be displayed at the end of the menu item. |

## Constructors

| | |
|---|---|
| [FioriMenuItem](-fiori-menu-item.md) | [JVM]<br>constructor(text: String, enabled: Boolean = true, leadingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, trailingIcon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null, trailingText: String? = null) |

## Types

| Name | Summary |
|---|---|
| [CREATOR](-c-r-e-a-t-o-r/index.md) | [JVM]<br>object [CREATOR](-c-r-e-a-t-o-r/index.md) : Parcelable.Creator&lt;[FioriMenuItem](index.md)&gt; |

## Functions

| Name | Summary |
|---|---|
| [describeContents](describe-contents.md) | [JVM]<br>open override fun [describeContents](describe-contents.md)(): Int |
| [writeToParcel](write-to-parcel.md) | [JVM]<br>open override fun [writeToParcel](write-to-parcel.md)(parcel: Parcel, flags: Int) |

## Properties

| Name | Summary |
|---|---|
| [enabled](enabled.md) | [JVM]<br>val [enabled](enabled.md): Boolean = true |
| [leadingIcon](leading-icon.md) | [JVM]<br>val [leadingIcon](leading-icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [text](text.md) | [JVM]<br>val [text](text.md): String |
| [trailingIcon](trailing-icon.md) | [JVM]<br>val [trailingIcon](trailing-icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = null |
| [trailingText](trailing-text.md) | [JVM]<br>val [trailingText](trailing-text.md): String? = null |
