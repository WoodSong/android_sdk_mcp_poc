//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.common](index.md)/[focusIndicatorBorder](focus-indicator-border.md)

# focusIndicatorBorder

[JVM]\

@Composable

fun Modifier.[focusIndicatorBorder](focus-indicator-border.md)(borderColor: Color? = null, borderWidth: Dp = 2.dp, borderPadding: Dp = 2.dp, shape: Shape? = null): Modifier

Applies a focus indicator border to a composable when it gains focus.

This modifier draws a border around the composable when it is focused. If a `shape` is provided, it uses that shape for the border. Otherwise, it defaults to a rectangle.

#### Return

A Modifier that applies a focus indicator border to the composable.

#### Parameters

JVM

| | |
|---|---|
| borderColor | The color of the focus border. Defaults to `SapFioriColorS2` from `MaterialTheme.fioriHorizonAttributes`. |
| borderWidth | The width of the focus border in density-independent pixels (dp). Defaults to 2.dp. |
| borderPadding | The padding around the border, expanding the border beyond the composable's original size. Defaults to 2.dp. |
| shape | The shape of the border. If null, a rectangle (`RoundedCornerShape(0.dp)`) is used. |

[JVM]\

@Composable

fun Modifier.[focusIndicatorBorder](focus-indicator-border.md)(isFocused: Boolean, borderColor: Color = MaterialTheme.fioriHorizonAttributes.SapFioriColorBorderSelected, borderWidth: Dp = 2.dp, borderPadding: Dp = 2.dp, shape: Shape? = null): Modifier

Applies a focus indicator border to a composable based on an explicit focus state.

This modifier draws a border around the composable when `isFocused` is `true`. If a `shape` is provided, it uses that shape for the border. Otherwise, it defaults to a rectangle.

#### Return

A Modifier that applies a focus indicator border to the composable.

#### Parameters

JVM

| | |
|---|---|
| isFocused | A boolean indicating whether the composable should display the focus border. |
| borderColor | The color of the focus border. Defaults to `SapFioriColorS2` from `MaterialTheme.fioriHorizonAttributes`. |
| borderWidth | The width of the focus border in density-independent pixels (dp). Defaults to 2.dp. |
| borderPadding | The padding around the border, expanding the border beyond the composable's original size. Defaults to 2.dp. |
| shape | The shape of the border. If null, a rectangle (`RoundedCornerShape(0.dp)`) is used. |
