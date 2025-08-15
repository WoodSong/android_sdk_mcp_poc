//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.inlinenotice.model](../index.md)/[InlineNoticeData](index.md)

# InlineNoticeData

data class [InlineNoticeData](index.md)(val showInlineNotice: Boolean = false, val icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(
            resId = R.drawable.ic_sap_icon_ai,
            contentDescription = null
        ), val text: CharSequence? = null, val hyperlinkText: CharSequence? = null) : Parcelable

Data class for the Inline notice.

#### Parameters

JVM

| | |
|---|---|
| showInlineNotice | whether to show the inline notice or not. The default value is false. |
| icon | the icon to be displayed in the inline notice. Default icon is provided if none is supplied. |
| text | the text to be displayed in the inline notice. The default text is provided if none is supplied. |
| hyperlinkText | the hyperlink text to be displayed in the inline notice. The default text is provided if none is supplied. |

## Constructors

| | |
|---|---|
| [InlineNoticeData](-inline-notice-data.md) | [JVM]<br>constructor(showInlineNotice: Boolean = false, icon: [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) = FioriIcon(             resId = R.drawable.ic_sap_icon_ai,             contentDescription = null         ), text: CharSequence? = null, hyperlinkText: CharSequence? = null) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [hyperlinkText](hyperlink-text.md) | [JVM]<br>val [hyperlinkText](hyperlink-text.md): CharSequence? = null |
| [icon](icon.md) | [JVM]<br>val [icon](icon.md): [FioriIcon](../../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md) |
| [showInlineNotice](show-inline-notice.md) | [JVM]<br>val [showInlineNotice](show-inline-notice.md): Boolean = false |
| [text](text.md) | [JVM]<br>val [text](text.md): CharSequence? = null |
