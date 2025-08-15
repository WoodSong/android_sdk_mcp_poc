//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.mdtext](index.md)/[FioriText](-fiori-text.md)

# FioriText

[JVM]\

@Composable

fun [~~FioriText~~](-fiori-text.md)(modifier: Modifier = Modifier, text: String, color: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, fontSize: TextUnit = TextUnit.Unspecified, fontStyle: FontStyle? = null, fontWeight: FontWeight? = FontWeight.Normal, fontFamily: FontFamily? = null, letterSpacing: TextUnit = TextUnit.Unspecified, textDecoration: TextDecoration? = null, textAlign: TextAlign? = null, lineHeight: TextUnit = 24.sp, overflow: TextOverflow = TextOverflow.Clip, softWrap: Boolean = true, maxLines: Int = Int.MAX_VALUE, minLines: Int = 1, onTextLayout: (TextLayoutResult) -&gt; Unit? = null, style: TextStyle = TextStyle.Default, markdownData: [MarkdownData](-markdown-data/index.md) = MarkdownData(), isTextSelectable: Boolean = false)

---

### Deprecated

Deprecated

#### Replace with

```kotlin
FioriMarkdownText
```
---

It is an unofficial API to adapt for markdown format string. This API is only for internal use at this stage

#### Parameters

JVM

| |
|---|
| modifier |
| text |
| color |
| fontSize |
| fontStyle |
| fontWeight |
| fontFamily |
| letterSpacing |
| textDecoration |
| textAlign |
| lineHeight |
| overflow |
| softWrap |
| maxLines |
| minLines |
| onTextLayout |
| style |
| markdownData | an object of [MarkdownData](-markdown-data/index.md) which configures markdown functionalities. |
| isTextSelectable | Whether the text is selectable for copying. Default is false. |
