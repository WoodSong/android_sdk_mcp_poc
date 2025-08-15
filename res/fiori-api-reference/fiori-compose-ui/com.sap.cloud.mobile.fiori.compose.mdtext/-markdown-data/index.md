//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.mdtext](../index.md)/[MarkdownData](index.md)

# MarkdownData

data class [~~MarkdownData~~](index.md)(val markdownEnabled: Boolean = false, val onMarkdownTextLayout: (Int) -&gt; Unit? = null, val imageLoader: ImageLoader? = null, val onLinkClicked: (String) -&gt; Unit? = null, val disableLinkMovementMethod: Boolean = false) : Parcelable---

### Deprecated

Deprecated. FioriText is deprecated. MarkdownData itself as the parameter for FioriText is also deprecated

---

Data class to configure markdown functionalities.

#### Parameters

JVM

| | |
|---|---|
| markdownEnabled | Whether markdown is enabled or disabled for the text. |
| onMarkdownTextLayout | When [markdownEnabled](markdown-enabled.md) is turned on, this callback will return the number of lines of the viewer |
| imageLoader | When [markdownEnabled](markdown-enabled.md) is turned on, the image loading will be handled by the it if it is not null. |
| onLinkClicked | When [markdownEnabled](markdown-enabled.md) is turned on, the hyperlink in markdown text will be intercept by it if it is not null. |
| disableLinkMovementMethod | this option will disable focusable on links inside the markdown text. Default is false. |

## Constructors

| | |
|---|---|
| [MarkdownData](-markdown-data.md) | [JVM]<br>constructor(markdownEnabled: Boolean = false, onMarkdownTextLayout: (Int) -&gt; Unit? = null, imageLoader: ImageLoader? = null, onLinkClicked: (String) -&gt; Unit? = null, disableLinkMovementMethod: Boolean = false) |

## Functions

| Name | Summary |
|---|---|
| [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [describeContents](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1578325224%2FFunctions%2F1885615859)(): Int |
| [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859) | [JVM]<br>abstract fun [writeToParcel](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scanner-config/index.md#-1754457655%2FFunctions%2F1885615859)(p0: Parcel, p1: Int) |

## Properties

| Name | Summary |
|---|---|
| [disableLinkMovementMethod](disable-link-movement-method.md) | [JVM]<br>val [disableLinkMovementMethod](disable-link-movement-method.md): Boolean = false |
| [imageLoader](image-loader.md) | [JVM]<br>val [imageLoader](image-loader.md): ImageLoader? = null |
| [markdownEnabled](markdown-enabled.md) | [JVM]<br>val [markdownEnabled](markdown-enabled.md): Boolean = false |
| [onLinkClicked](on-link-clicked.md) | [JVM]<br>val [onLinkClicked](on-link-clicked.md): (String) -&gt; Unit? = null |
| [onMarkdownTextLayout](on-markdown-text-layout.md) | [JVM]<br>val [onMarkdownTextLayout](on-markdown-text-layout.md): (Int) -&gt; Unit? = null |
