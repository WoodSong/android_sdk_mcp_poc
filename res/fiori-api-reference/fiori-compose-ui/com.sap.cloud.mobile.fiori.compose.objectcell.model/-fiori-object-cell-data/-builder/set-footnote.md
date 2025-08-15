//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../../index.md)/[FioriObjectCellData](../index.md)/[Builder](index.md)/[setFootnote](set-footnote.md)

# setFootnote

[JVM]\
fun [setFootnote](set-footnote.md)(footnote: String?): [FioriObjectCellData.Builder](index.md)

Set the Footnote to Fiori Object Cell. User can define the display line number by `FioriObjectCellDefaults.styles(footnoteDisplayLineMaxNumber)`.

#### Parameters

JVM

| | |
|---|---|
| footnote | The text for the footnote area. |

#### Throws

| | |
|---|---|
| IllegalArgumentException | if both `footnote` and `annotatedFootnote` are set. |
