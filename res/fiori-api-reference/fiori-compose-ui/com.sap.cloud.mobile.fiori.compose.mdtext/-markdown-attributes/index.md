//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.mdtext](../index.md)/[MarkdownAttributes](index.md)

# MarkdownAttributes

data class [MarkdownAttributes](index.md)(val onLinkClicked: ([Action](../../mdtext.model/-action/index.md)) -&gt; Unit? = null, val actionsAvailable: (List&lt;[Action](../../mdtext.model/-action/index.md)&gt;) -&gt; Unit = {}, val disableLinkMovementMethod: Boolean = false) : Parcelable

Data class to configure markdown functionalities.

#### Parameters

JVM

| | |
|---|---|
| onLinkClicked | The hyperlink in markdown text will be intercept by it if it is not null. |
| actionsAvailable | Callbacks all the hyperlinks in the markdown text in a list once it is recognized. |
| disableLinkMovementMethod | this option will disable focusable on links inside the markdown text. Default is false. |

## Constructors

| | |
|---|---|
| [MarkdownAttributes](-markdown-attributes.md) | [JVM]<br>constructor(onLinkClicked: ([Action](../../mdtext.model/-action/index.md)) -&gt; Unit? = null, actionsAvailable: (List&lt;[Action](../../mdtext.model/-action/index.md)&gt;) -&gt; Unit = {}, disableLinkMovementMethod: Boolean = false) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [actionsAvailable](actions-available.md) | [JVM]<br>val [actionsAvailable](actions-available.md): (List&lt;[Action](../../mdtext.model/-action/index.md)&gt;) -&gt; Unit |
| [disableLinkMovementMethod](disable-link-movement-method.md) | [JVM]<br>val [disableLinkMovementMethod](disable-link-movement-method.md): Boolean = false |
| [onLinkClicked](on-link-clicked.md) | [JVM]<br>val [onLinkClicked](on-link-clicked.md): ([Action](../../mdtext.model/-action/index.md)) -&gt; Unit? = null |
