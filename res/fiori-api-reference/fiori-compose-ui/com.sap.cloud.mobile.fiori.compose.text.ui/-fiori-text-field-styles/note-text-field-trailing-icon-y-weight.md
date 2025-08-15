//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.text.ui](../index.md)/[FioriTextFieldStyles](index.md)/[noteTextFieldTrailingIconYWeight](note-text-field-trailing-icon-y-weight.md)

# noteTextFieldTrailingIconYWeight

[JVM]\

@Composable

abstract fun [noteTextFieldTrailingIconYWeight](note-text-field-trailing-icon-y-weight.md)(): State&lt;Float&gt;

The y weight of the trailing icon and used to control the y position of the trailing icon. It's value was between -0.5f and 0.5f. By default, it was 0f and the icon was always center vertical in the text field even the height of text field changed. To set it -0.5f will move the icon to the top of the text field(top padding declared with parameter, noteTextFieldTrailingIconPaddingValues, was used for the space between the text field and icon) and 0.5f will move the icon to the bottom of the text field((bottom padding declared with parameter, noteTextFieldTrailingIconPaddingValues, was used for the space between the icon and text field).
