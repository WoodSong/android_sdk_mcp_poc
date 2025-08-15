//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.barcode.processor](../../index.md)/[AssociatedHyperlink](../index.md)/[Builder](index.md)/[appendNormalString](append-normal-string.md)

# appendNormalString

[JVM]\
fun [appendNormalString](append-normal-string.md)(input: String): [AssociatedHyperlink.Builder](index.md)

Append string that will not be recognized as hyperlink at once<br>.

Further invoking on [setHyperlinksForKeywords](set-hyperlinks-for-keywords.md) may look back at the normal string that has already been appended and count those ones matches the keywords as hyperlink

#### Return

[Builder](index.md)

#### Parameters

JVM

| | |
|---|---|
| input | Normal input string |
