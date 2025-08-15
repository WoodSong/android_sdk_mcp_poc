//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.dropdownmenu](../index.md)/[FioriDropdownMenuDefaults](index.md)

# FioriDropdownMenuDefaults

[JVM]\
object [FioriDropdownMenuDefaults](index.md)

Contains default values used for DropdownMenuItem.

## Functions

| Name | Summary |
|---|---|
| [colors](colors.md) | [JVM]<br>@Composable<br>fun [colors](colors.md)(backgroundColorSelected: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS5, textColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, leadingIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, trailingIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, disabledTextColor: Color = Color.Unspecified, disabledLeadingIconColor: Color = Color.Unspecified, disabledTrailingIconColor: Color = Color.Unspecified, menuItemColors: MenuItemColors = MenuDefaults.itemColors(             textColor = textColor,             leadingIconColor = leadingIconColor,             trailingIconColor = trailingIconColor,             disabledTextColor = disabledTextColor,             disabledLeadingIconColor = disabledLeadingIconColor,             disabledTrailingIconColor = disabledTrailingIconColor,         )): [DropdownMenuColors](../-dropdown-menu-colors/index.md)<br>Returns the default MenuItemColors for menus as well as a additional color for selected item background color. |
| [styles](styles.md) | [JVM]<br>@Composable<br>fun [styles](styles.md)(verticalPadding: Dp = 8.dp, menuItemHeight: Dp = 48.dp, dropdownMenuItemContentPadding: PaddingValues = DropdownMenuItemContentPadding): [DropdownMenuStyles](../-dropdown-menu-styles/index.md)<br>Returns the default [DropdownMenuStyles](../-dropdown-menu-styles/index.md) for menus. This composable allows customization of the default styles. |
| [textStyles](text-styles.md) | [JVM]<br>@Composable<br>fun [textStyles](text-styles.md)(textStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody1, trailingTextStyle: TextStyle = MaterialTheme.fioriHorizonAttributes.textAppearanceBody1): [DropdownTextStyles](../-dropdown-text-styles/index.md)<br>Returns the default [DropdownTextStyles](../-dropdown-text-styles/index.md) for menus. This composable allows customization of the the default item text styles. |
