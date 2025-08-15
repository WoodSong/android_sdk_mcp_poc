//[fiori-compose-ui](../../index.md)/[mdtext.model](index.md)/[ParseToMarkdownString](-parse-to-markdown-string.md)

# ParseToMarkdownString

[JVM]\

@Composable

fun [ParseToMarkdownString](-parse-to-markdown-string.md)(modifier: Modifier = Modifier, input: String, lineHeight: TextUnit = TextUnit.Unspecified, fontSize: TextUnit = TextUnit.Unspecified, letterSpacing: TextUnit = TextUnit.Unspecified, linkClickedCallback: [LinkClickedListener](-link-clicked-listener/index.md)? = null, disableLinkFocusBackground: Boolean = false, markdownTextColors: [MarkdownTextColors](../com.sap.cloud.mobile.fiori.compose.mdtext/-markdown-text-colors/index.md) = MarkdownTextDefaults.color(), stringCallback: (AnnotatedString, MutableMap&lt;String, InlineTextContent&gt;, List&lt;[Action](-action/index.md)&gt;) -&gt; Unit = {
        _,_,_-&gt;
    })

This is a util function to parse normal string into annotatedString. The annotatedString called back in [stringCallback](-parse-to-markdown-string.md) can be displayed in Text composable and will render the [input](-parse-to-markdown-string.md) in Markdown format correctly. Remember also append the InlineTextContent map called back in [stringCallback](-parse-to-markdown-string.md) in the Text.

The [modifier](-parse-to-markdown-string.md) should be the same one applied to the Text to make the measurement correct.

Keep in mind this function should be invoked along with the Text in the same container so that this composable function can figure out the size of parent container to correctly render the Markdown string. [lineHeight](-parse-to-markdown-string.md),[fontSize](-parse-to-markdown-string.md) and [letterSpacing](-parse-to-markdown-string.md) should be of the same value set to the Text to be rendered to correctly locate Markdown attributes.

[markdownTextColors](-parse-to-markdown-string.md) can be used to customize the span color for corresponding components.

[linkClickedCallback](-parse-to-markdown-string.md) is the callback that will be triggered on any links clicked in the annotatedString. Set it to null then the link will be handled by the default LocalUriHandler.
