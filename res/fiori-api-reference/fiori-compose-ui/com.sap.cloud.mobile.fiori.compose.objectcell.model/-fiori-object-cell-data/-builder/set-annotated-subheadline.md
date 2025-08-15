//[fiori-compose-ui](../../../../index.md)/[com.sap.cloud.mobile.fiori.compose.objectcell.model](../../index.md)/[FioriObjectCellData](../index.md)/[Builder](index.md)/[setAnnotatedSubheadline](set-annotated-subheadline.md)

# setAnnotatedSubheadline

[JVM]\
fun [setAnnotatedSubheadline](set-annotated-subheadline.md)(annotatedSubheadline: MutableState&lt;AnnotatedString&gt;?): [FioriObjectCellData.Builder](index.md)

Set the AnnotatedString type Subheadline to Fiori Object Cell. User can define the display line number by `FioriObjectCellDefaults.styles(subheadlineDisplayLineMaxNumber)`.

#### Parameters

JVM

| | |
|---|---|
| annotatedSubheadline | The `AnnotatedString` for the subheadline. |

#### Throws

| | |
|---|---|
| IllegalArgumentException | if both `subheadline` and `annotatedSubheadline` are set. |
