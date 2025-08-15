//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../../index.md)/[FioriObjectCellData](../index.md)/[Builder](index.md)/[setAnnotatedFootnote](set-annotated-footnote.md)

# setAnnotatedFootnote

[JVM]\
fun [setAnnotatedFootnote](set-annotated-footnote.md)(annotatedFootnote: MutableState&lt;AnnotatedString&gt;?): [FioriObjectCellData.Builder](index.md)

Set the AnnotatedString type Footnote to Fiori Object Cell. User can define the display line number by `FioriObjectCellDefaults.styles(footnoteDisplayLineMaxNumber)`.

#### Parameters

JVM

| | |
|---|---|
| annotatedFootnote | The `AnnotatedString` for the footnote. |

#### Throws

| | |
|---|---|
| IllegalArgumentException | if both `footnote` and `annotatedFootnote` are set. |
