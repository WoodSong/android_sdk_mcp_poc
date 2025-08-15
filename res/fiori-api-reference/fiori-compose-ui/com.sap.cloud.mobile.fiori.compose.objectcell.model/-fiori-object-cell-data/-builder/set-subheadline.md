//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../../index.md)/[FioriObjectCellData](../index.md)/[Builder](index.md)/[setSubheadline](set-subheadline.md)

# setSubheadline

[JVM]\
fun [setSubheadline](set-subheadline.md)(subheadline: String?): [FioriObjectCellData.Builder](index.md)

Set the String type Subheadline to Fiori Object Cell. User can define the display line number by `FioriObjectCellDefaults.styles(subheadlineDisplayLineMaxNumber)`.

#### Parameters

JVM

| | |
|---|---|
| subheadline | The text to be displayed in the subheadline area. |

#### Throws

| | |
|---|---|
| IllegalArgumentException | if both `subheadline` and `annotatedSubheadline` are set. |
