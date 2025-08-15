//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.dropdownmenu](../index.md)/[FioriDropdownMenuDefaults](index.md)/[colors](colors.md)

# colors

[JVM]\

@Composable

fun [colors](colors.md)(backgroundColorSelected: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorS5, textColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, leadingIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, trailingIconColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorT1, disabledTextColor: Color = Color.Unspecified, disabledLeadingIconColor: Color = Color.Unspecified, disabledTrailingIconColor: Color = Color.Unspecified, menuItemColors: MenuItemColors = MenuDefaults.itemColors(
            textColor = textColor,
            leadingIconColor = leadingIconColor,
            trailingIconColor = trailingIconColor,
            disabledTextColor = disabledTextColor,
            disabledLeadingIconColor = disabledLeadingIconColor,
            disabledTrailingIconColor = disabledTrailingIconColor,
        )): [DropdownMenuColors](../-dropdown-menu-colors/index.md)

Returns the default MenuItemColors for menus as well as a additional color for selected item background color.

#### See also

| |
|---|
| MenuDefaults.itemColors |
