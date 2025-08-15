//[fiori-compose-ui](../../../index.md)/[com.sap.cloud.mobile.fiori.compose.appbar.model](../index.md)/[LeadingAction](index.md)

# LeadingAction

[JVM]\
data class [LeadingAction](index.md)(val symbol: [ActionImage](../-action-image/index.md), val contentDescription: String = &quot;&quot;, val action: () -&gt; Unit, var enabled: Boolean = true)

Action that is bound to the top left icon button. Developer may bind different [LeadingAction](index.md) under different context

## Constructors

| | |
|---|---|
| [LeadingAction](-leading-action.md) | [JVM]<br>constructor(symbol: [ActionImage](../-action-image/index.md), contentDescription: String = &quot;&quot;, action: () -&gt; Unit, enabled: Boolean = true) |

## Properties

| Name | Summary |
|---|---|
| [action](action.md) | [JVM]<br>val [action](action.md): () -&gt; Unit<br>The action that will be executed on clicking the icon button |
| [contentDescription](content-description.md) | [JVM]<br>val [contentDescription](content-description.md): String<br>The content description of the icon button |
| [enabled](enabled.md) | [JVM]<br>var [enabled](enabled.md): Boolean |
| [symbol](symbol.md) | [JVM]<br>val [symbol](symbol.md): [ActionImage](../-action-image/index.md)<br>The symbol that will be displayed at top left of FioriTopAppBar |
