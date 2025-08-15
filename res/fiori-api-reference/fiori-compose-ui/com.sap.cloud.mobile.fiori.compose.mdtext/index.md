//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.mdtext](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [MarkdownAttributes](-markdown-attributes/index.md) | [JVM]<br>data class [MarkdownAttributes](-markdown-attributes/index.md)(val onLinkClicked: ([Action](../mdtext.model/-action/index.md)) -&gt; Unit? = null, val actionsAvailable: (List&lt;[Action](../mdtext.model/-action/index.md)&gt;) -&gt; Unit = {}, val disableLinkMovementMethod: Boolean = false) : Parcelable<br>Data class to configure markdown functionalities. |
| [MarkdownData](-markdown-data/index.md) | [JVM]<br>data class [~~MarkdownData~~](-markdown-data/index.md)(val markdownEnabled: Boolean = false, val onMarkdownTextLayout: (Int) -&gt; Unit? = null, val imageLoader: ImageLoader? = null, val onLinkClicked: (String) -&gt; Unit? = null, val disableLinkMovementMethod: Boolean = false) : Parcelable<br>Data class to configure markdown functionalities. |
| [MarkdownTextColors](-markdown-text-colors/index.md) | [JVM]<br>interface [MarkdownTextColors](-markdown-text-colors/index.md) |
| [MarkdownTextDefaults](-markdown-text-defaults/index.md) | [JVM]<br>object [MarkdownTextDefaults](-markdown-text-defaults/index.md) |

## Functions

| Name | Summary |
|---|---|
| [FioriMarkdownText](-fiori-markdown-text.md) | [JVM]<br>@Composable<br>fun [FioriMarkdownText](-fiori-markdown-text.md)(modifier: Modifier = Modifier, text: String, color: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, fontSize: TextUnit = TextUnit.Unspecified, fontStyle: FontStyle? = null, fontWeight: FontWeight? = FontWeight.Normal, fontFamily: FontFamily? = null, letterSpacing: TextUnit = TextUnit.Unspecified, textDecoration: TextDecoration? = null, textAlign: TextAlign? = null, lineHeight: TextUnit = 24.sp, overflow: TextOverflow = TextOverflow.Clip, softWrap: Boolean = true, maxLines: Int = Int.MAX_VALUE, minLines: Int = 1, onTextLayout: (TextLayoutResult) -&gt; Unit = {}, style: TextStyle = LocalTextStyle.current, markdownAttributes: [MarkdownAttributes](-markdown-attributes/index.md) = MarkdownAttributes(), markdownTextColors: [MarkdownTextColors](-markdown-text-colors/index.md) = MarkdownTextDefaults.color(), isTextSelectable: Boolean = false)<br>It is an unofficial API to adapt for markdown format string. This API is only for internal use at this stage |
| [FioriText](-fiori-text.md) | [JVM]<br>@Composable<br>fun [~~FioriText~~](-fiori-text.md)(modifier: Modifier = Modifier, text: String, color: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, fontSize: TextUnit = TextUnit.Unspecified, fontStyle: FontStyle? = null, fontWeight: FontWeight? = FontWeight.Normal, fontFamily: FontFamily? = null, letterSpacing: TextUnit = TextUnit.Unspecified, textDecoration: TextDecoration? = null, textAlign: TextAlign? = null, lineHeight: TextUnit = 24.sp, overflow: TextOverflow = TextOverflow.Clip, softWrap: Boolean = true, maxLines: Int = Int.MAX_VALUE, minLines: Int = 1, onTextLayout: (TextLayoutResult) -&gt; Unit? = null, style: TextStyle = TextStyle.Default, markdownData: [MarkdownData](-markdown-data/index.md) = MarkdownData(), isTextSelectable: Boolean = false)<br>It is an unofficial API to adapt for markdown format string. This API is only for internal use at this stage |
