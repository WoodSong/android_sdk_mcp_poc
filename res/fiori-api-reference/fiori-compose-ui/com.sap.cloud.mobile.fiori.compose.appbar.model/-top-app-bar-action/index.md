//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.appbar.model](../index.md)/[TopAppBarAction](index.md)

# TopAppBarAction

[JVM]\
data class [TopAppBarAction](index.md)(val title: String = &quot;&quot;, val contentDescription: String = &quot;&quot;, val symbol: [ActionSymbol](../-action-symbol/index.md)? = null, var enabled: Boolean = true, val customizedButton: @ComposableRowScope.() -&gt; Unit? = null, val action: () -&gt; Unit = {}, val colors: [FioriTextButtonColor](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-color/index.md)? = null, val fonts: [FioriButtonFont](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-font/index.md)? = null, val styles: [FioriTextButtonStyles](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-styles/index.md)? = null)

Action that is bound to the top right menu button.(Or the menu item in dropdown menu if overflowed)

## Constructors

| | |
|---|---|
| [TopAppBarAction](-top-app-bar-action.md) | [JVM]<br>constructor(title: String = &quot;&quot;, contentDescription: String = &quot;&quot;, symbol: [ActionSymbol](../-action-symbol/index.md)? = null, enabled: Boolean = true, customizedButton: @ComposableRowScope.() -&gt; Unit? = null, action: () -&gt; Unit = {}, colors: [FioriTextButtonColor](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-color/index.md)? = null, fonts: [FioriButtonFont](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-font/index.md)? = null, styles: [FioriTextButtonStyles](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-styles/index.md)? = null) |

## Properties

| Name | Summary |
|---|---|
| [action](action.md) | [JVM]<br>val [action](action.md): () -&gt; Unit<br>The action that will be executed on clicking menu. |
| [colors](colors.md) | [JVM]<br>val [colors](colors.md): [FioriTextButtonColor](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-color/index.md)? = null<br>The colors that will be applied to the action button. Use [FioriTextButtonDefault.color](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-default/color.md) function to create the customized colors. |
| [contentDescription](content-description.md) | [JVM]<br>val [contentDescription](content-description.md): String |
| [customizedButton](customized-button.md) | [JVM]<br>val [customizedButton](customized-button.md): @ComposableRowScope.() -&gt; Unit? = null<br>The customized composable that to be displayed if the menu is not overflowed as menu item in dropdown menu. |
| [enabled](enabled.md) | [JVM]<br>var [enabled](enabled.md): Boolean<br>Indicates whether the menu item is enabled. For avatar items, the [enabled](enabled.md) attribute will not work as [enabled](enabled.md) state is not defined on avatar. Meanwhile for customized buttons, if they are not overflowed in dropdown menu, developers will need to apply [enabled](enabled.md) on the customized button on their own. |
| [fonts](fonts.md) | [JVM]<br>val [fonts](fonts.md): [FioriButtonFont](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-font/index.md)? = null<br>The fonts that will be applied to the action button. Use [FioriTextButtonDefault.font](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-default/font.md) function to create the customized fonts. |
| [styles](styles.md) | [JVM]<br>val [styles](styles.md): [FioriTextButtonStyles](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-styles/index.md)? = null<br>The styles that will be applied to the action button. Use [FioriTextButtonDefault.styles](../../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-default/styles.md) function to create the customized styles. |
| [symbol](symbol.md) | [JVM]<br>val [symbol](symbol.md): [ActionSymbol](../-action-symbol/index.md)? = null<br>The icon to be displayed if exists |
| [title](title.md) | [JVM]<br>val [title](title.md): String<br>The title of the menu button/item |
