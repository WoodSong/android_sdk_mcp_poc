//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.appbar.model](index.md)

# Package-level declarations

## Types

| Name | Summary |
|---|---|
| [ActionImage](-action-image/index.md) | [JVM]<br>class [ActionImage](-action-image/index.md) |
| [ActionSymbol](-action-symbol/index.md) | [JVM]<br>class [ActionSymbol](-action-symbol/index.md) |
| [FioriTopAppBarModel](-fiori-top-app-bar-model/index.md) | [JVM]<br>data class [FioriTopAppBarModel](-fiori-top-app-bar-model/index.md)(val title: String = &quot;&quot;, val subtitle: String? = null) : Parcelable<br>Content to be displayed at the FioriTopAppBar |
| [LeadingAction](-leading-action/index.md) | [JVM]<br>data class [LeadingAction](-leading-action/index.md)(val symbol: [ActionImage](-action-image/index.md), val contentDescription: String = &quot;&quot;, val action: () -&gt; Unit, var enabled: Boolean = true)<br>Action that is bound to the top left icon button. Developer may bind different [LeadingAction](-leading-action/index.md) under different context |
| [SymbolShape](-symbol-shape/index.md) | [JVM]<br>enum [SymbolShape](-symbol-shape/index.md) : Enum&lt;[SymbolShape](-symbol-shape/index.md)&gt; |
| [TopAppBarAction](-top-app-bar-action/index.md) | [JVM]<br>data class [TopAppBarAction](-top-app-bar-action/index.md)(val title: String = &quot;&quot;, val contentDescription: String = &quot;&quot;, val symbol: [ActionSymbol](-action-symbol/index.md)? = null, var enabled: Boolean = true, val customizedButton: @ComposableRowScope.() -&gt; Unit? = null, val action: () -&gt; Unit = {}, val colors: [FioriTextButtonColor](../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-color/index.md)? = null, val fonts: [FioriButtonFont](../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-button-font/index.md)? = null, val styles: [FioriTextButtonStyles](../com.sap.cloud.mobile.fiori.compose.button.ui/-fiori-text-button-styles/index.md)? = null)<br>Action that is bound to the top right menu button.(Or the menu item in dropdown menu if overflowed) |
