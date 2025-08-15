//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.topbarmenu](../index.md)/[ActionMeta](index.md)

# ActionMeta

data class [ActionMeta](index.md)(val text: String? = &quot;&quot;, val enabled: Boolean? = true, val image: ImageVector, val leadingIcon: ImageVector? = null, val trailingIcon: ImageVector? = null, val action: ([ActionMeta](index.md)) -&gt; Unit? = null, val colors: [TopBarMenuActionColors](../-top-bar-menu-action-colors/index.md)? = null, val modifies: [TopBarMenuActionModifies](../-top-bar-menu-action-modifies/index.md)? = null, val font: [FioriButtonFont](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-font/index.md)? = null, val menuItemTextStyle: TextStyle? = null)

Data class for the actions of the AppTopBar or item of the DropdownMenu.

#### Parameters

JVM

| | |
|---|---|
| text | the label of DropdownMenuItem. |
| enabled | controls the enabled state of DropdownMenuItem |
| image | the icon of actions |
| leadingIcon | optional leading icon to be displayed at the beginning of the item's text |
| trailingIcon | optional trailing icon to be displayed at the end of the item's text |
| action | called when this action button is clicked |
| colors | the contentDescription of icon |
| modifies | the contentDescription of icon |
| font | the fonts that will be applied to the item's text |
| menuItemTextStyle | the textStyle that will be applied to the item's text |

## Constructors

| | |
|---|---|
| [ActionMeta](-action-meta.md) | [JVM]<br>constructor(text: String? = &quot;&quot;, enabled: Boolean? = true, image: ImageVector, leadingIcon: ImageVector? = null, trailingIcon: ImageVector? = null, action: ([ActionMeta](index.md)) -&gt; Unit? = null, colors: [TopBarMenuActionColors](../-top-bar-menu-action-colors/index.md)? = null, modifies: [TopBarMenuActionModifies](../-top-bar-menu-action-modifies/index.md)? = null, font: [FioriButtonFont](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-font/index.md)? = null, menuItemTextStyle: TextStyle? = null) |

## Properties

| Name | Summary |
|---|---|
| [action](action.md) | [JVM]<br>val [action](action.md): ([ActionMeta](index.md)) -&gt; Unit? = null |
| [colors](colors.md) | [JVM]<br>val [colors](colors.md): [TopBarMenuActionColors](../-top-bar-menu-action-colors/index.md)? = null |
| [enabled](enabled.md) | [JVM]<br>val [enabled](enabled.md): Boolean? = true |
| [font](font.md) | [JVM]<br>val [font](font.md): [FioriButtonFont](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-font/index.md)? = null |
| [image](image.md) | [JVM]<br>val [image](image.md): ImageVector |
| [leadingIcon](leading-icon.md) | [JVM]<br>val [leadingIcon](leading-icon.md): ImageVector? = null |
| [menuItemTextStyle](menu-item-text-style.md) | [JVM]<br>val [menuItemTextStyle](menu-item-text-style.md): TextStyle? = null |
| [modifies](modifies.md) | [JVM]<br>val [modifies](modifies.md): [TopBarMenuActionModifies](../-top-bar-menu-action-modifies/index.md)? = null |
| [text](text.md) | [JVM]<br>val [text](text.md): String? |
| [trailingIcon](trailing-icon.md) | [JVM]<br>val [trailingIcon](trailing-icon.md): ImageVector? = null |
