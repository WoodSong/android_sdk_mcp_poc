//[fiori-compose-ui](../../index.md)/[mdtext.model](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [Action](-action/index.md) | [JVM]<br>class [Action](-action/index.md)(val url: String, val title: String) |
| [LinkClickedListener](-link-clicked-listener/index.md) | [JVM]<br>interface [LinkClickedListener](-link-clicked-listener/index.md) |
| [MarkdownInput](-markdown-input/index.md) | [JVM]<br>class [MarkdownInput](-markdown-input/index.md)(val annotatedString: AnnotatedString, val contentMap: MutableMap&lt;String, InlineTextContent&gt; = mutableMapOf()) |

## Functions

| Name | Summary |
|---|---|
| [ParseToMarkdownString](-parse-to-markdown-string.md) | [JVM]<br>@Composable<br>fun [ParseToMarkdownString](-parse-to-markdown-string.md)(modifier: Modifier = Modifier, input: String, lineHeight: TextUnit = TextUnit.Unspecified, fontSize: TextUnit = TextUnit.Unspecified, letterSpacing: TextUnit = TextUnit.Unspecified, linkClickedCallback: [LinkClickedListener](-link-clicked-listener/index.md)? = null, disableLinkFocusBackground: Boolean = false, markdownTextColors: [MarkdownTextColors](../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-text-colors/index.md) = MarkdownTextDefaults.color(), stringCallback: (AnnotatedString, MutableMap&lt;String, InlineTextContent&gt;, List&lt;[Action](-action/index.md)&gt;) -&gt; Unit = {         _,_,_-&gt;     })<br>This is a util function to parse normal string into annotatedString. The annotatedString called back in [stringCallback](-parse-to-markdown-string.md) can be displayed in Text composable and will render the [input](-parse-to-markdown-string.md) in Markdown format correctly. Remember also append the InlineTextContent map called back in [stringCallback](-parse-to-markdown-string.md) in the Text. |
