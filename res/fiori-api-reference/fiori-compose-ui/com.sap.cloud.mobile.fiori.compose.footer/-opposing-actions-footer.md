//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.footer](index.md)/[OpposingActionsFooter](-opposing-actions-footer.md)

# OpposingActionsFooter

[JVM]\

@Composable

fun [OpposingActionsFooter](-opposing-actions-footer.md)(modifier: Modifier = Modifier, primaryButton: @Composable() -&gt; Unit? = null, secondaryButton: @Composable() -&gt; Unit? = null, helperText: @Composable() -&gt; Unit? = null, divider: @Composable() -&gt; Unit? = null, elevation: Dp = 0.dp, colors: [PersistentFooterColors](-persistent-footer-colors/index.md) = PersistentFooterDefaults.colors(), styles: [PersistentFooterStyles](-persistent-footer-styles/index.md) = PersistentFooterDefaults.styles())

An out of the box footer that supports opposing actions, that is, 2 buttons are placed at opposite ends of each other in the footer. An optional helper text is also supported and placed at the center of the footer.

#### Parameters

JVM

| | |
|---|---|
| primaryButton | a composable to be displayed at the end of the footer |
| modifier | optional Modifier |
| secondaryButton | an optional composable to be displayed on the opposing side of the primary button (i.e. the start of the footer) |
| helperText | an optional composable centered in the footer |
| divider | an optional composable to be used as the divider |
| elevation | optional elevation to apply to the footer, default is 0 |
| colors | colors to be applied to the PersistentFooter |
| styles | styles to be applied to the PersistentFooter |
