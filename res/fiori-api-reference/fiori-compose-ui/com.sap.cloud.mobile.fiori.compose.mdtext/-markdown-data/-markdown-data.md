//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.mdtext](../index.md)/[MarkdownData](index.md)/[MarkdownData](-markdown-data.md)

# MarkdownData

[JVM]\
constructor(markdownEnabled: Boolean = false, onMarkdownTextLayout: (Int) -&gt; Unit? = null, imageLoader: ImageLoader? = null, onLinkClicked: (String) -&gt; Unit? = null, disableLinkMovementMethod: Boolean = false)

#### Parameters

JVM

| | |
|---|---|
| markdownEnabled | Whether markdown is enabled or disabled for the text. |
| onMarkdownTextLayout | When markdownEnabled is turned on, this callback will return the number of lines of the viewer |
| imageLoader | When markdownEnabled is turned on, the image loading will be handled by the it if it is not null. |
| onLinkClicked | When markdownEnabled is turned on, the hyperlink in markdown text will be intercept by it if it is not null. |
| disableLinkMovementMethod | this option will disable focusable on links inside the markdown text. Default is false. |
