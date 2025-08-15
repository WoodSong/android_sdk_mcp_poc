//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.barcode.processor](../../index.md)/[AssociatedHyperlink](../index.md)/[Builder](index.md)

# Builder

[JVM]\
class [Builder](index.md)

## Constructors

| | |
|---|---|
| [Builder](-builder.md) | [JVM]<br>constructor() |

## Functions

| Name | Summary |
|---|---|
| [appendKeyword](append-keyword.md) | [JVM]<br>fun [appendKeyword](append-keyword.md)(keyword: String, url: String): [AssociatedHyperlink.Builder](index.md)<br>[keyword](append-keyword.md) will be appended at the end of the string so far has been appended in [Builder](index.md). On clicking the [keyword](append-keyword.md), [url](append-keyword.md) will be opened via LocalUriHandler |
| [appendNormalString](append-normal-string.md) | [JVM]<br>fun [appendNormalString](append-normal-string.md)(input: String): [AssociatedHyperlink.Builder](index.md)<br>Append string that will not be recognized as hyperlink at once<br>. |
| [build](build.md) | [JVM]<br>fun [build](build.md)(): [AssociatedHyperlink](../index.md) |
| [setHyperlinksForKeywords](set-hyperlinks-for-keywords.md) | [JVM]<br>fun [setHyperlinksForKeywords](set-hyperlinks-for-keywords.md)(keyword: String, url: String): [AssociatedHyperlink.Builder](index.md)<br>Set hyperlinks for keywords.<br> |
