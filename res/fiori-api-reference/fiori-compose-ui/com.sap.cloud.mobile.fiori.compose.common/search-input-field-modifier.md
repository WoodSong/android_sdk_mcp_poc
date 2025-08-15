//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](index.md)/[searchInputFieldModifier](search-input-field-modifier.md)

# searchInputFieldModifier

[JVM]\

@Composable

fun Modifier.[searchInputFieldModifier](search-input-field-modifier.md)(interactionSource: MutableInteractionSource = remember { MutableInteractionSource() }, hoverColor: Color = MaterialTheme.colorScheme.onSurface.copy(alpha = 0.08f), focusedColor: Color = Color.Unspecified, defaultBackgroundColor: Color = Color.Transparent, rippleColor: Color = MaterialTheme.colorScheme.onSurface.copy(alpha = 0.1f), shape: Shape = RoundedCornerShape(30.dp)): Modifier

Fiori Modifier to setting status of hovered, pressed, focused.

#### Parameters

JVM

| | |
|---|---|
| interactionSource | Interaction source to track component states (hover, press, focus). |
| hoverColor | Color when component is hovered. |
| focusedColor | Color when component is focused. |
| defaultBackgroundColor | Default background color. |
| rippleColor | Color of the ripple effect. |
| shape | Shape of the component (rounded corners with 30dp radius by default). |
