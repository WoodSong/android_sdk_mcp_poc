//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.footer](../index.md)/[ActionMode](index.md)

# ActionMode

[JVM]\
enum [ActionMode](index.md) : Enum&lt;[ActionMode](index.md)&gt; 

There are 3 layout modes for the [PersistentFooter](../-persistent-footer.md), pass the [ActionMode](index.md) parameter into the [PersistentFooter](../-persistent-footer.md) composable function to configure how the footer should be laid out:

1. 
   [ActionMode.RelatedActions](-related-actions/index.md) groups the buttons together at the end of the footer. The overflow icon button is only supported in this layout. The tertiary button is also only supported in this layout (but only on larger screens). This is the default layout.
2. 
   [ActionMode.OpposingActions](-opposing-actions/index.md)  which align the buttons on opposite ends of each other. The optional helper text is supported in this layout and is placed at the center of the opposing buttons.
3. 
   [ActionMode.SingleActionFillMaxWidth](-single-action-fill-max-width/index.md) which only supports the primary button and and its width fills both ends of the footer.

## Entries

| | |
|---|---|
| [RelatedActions](-related-actions/index.md) | [JVM]<br>[RelatedActions](-related-actions/index.md) |
| [OpposingActions](-opposing-actions/index.md) | [JVM]<br>[OpposingActions](-opposing-actions/index.md) |
| [SingleActionFillMaxWidth](-single-action-fill-max-width/index.md) | [JVM]<br>[SingleActionFillMaxWidth](-single-action-fill-max-width/index.md) |

## Functions

| Name | Summary |
|---|---|
| [valueOf](value-of.md) | [JVM]<br>fun [valueOf](value-of.md)(value: String): [ActionMode](index.md)<br>Returns the enum constant of this type with the specified name. The string must match exactly an identifier used to declare an enum constant in this type. (Extraneous whitespace characters are not permitted.) |
| [values](values.md) | [JVM]<br>fun [values](values.md)(): Array&lt;[ActionMode](index.md)&gt;<br>Returns an array containing the constants of this enum type, in the order they're declared. |

## Properties

| Name | Summary |
|---|---|
| [name](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scan-mode/-p-r-e-f-i-x_-s-u-f-f-i-x/index.md#-372974862%2FProperties%2F1885615859) | [JVM]<br>val [name](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scan-mode/-p-r-e-f-i-x_-s-u-f-f-i-x/index.md#-372974862%2FProperties%2F1885615859): String |
| [ordinal](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scan-mode/-p-r-e-f-i-x_-s-u-f-f-i-x/index.md#-739389684%2FProperties%2F1885615859) | [JVM]<br>val [ordinal](../../com.sap.cloud.mobile.fiori.compose.text.util/-fiori-bluetooth-scan-mode/-p-r-e-f-i-x_-s-u-f-f-i-x/index.md#-739389684%2FProperties%2F1885615859): Int |
