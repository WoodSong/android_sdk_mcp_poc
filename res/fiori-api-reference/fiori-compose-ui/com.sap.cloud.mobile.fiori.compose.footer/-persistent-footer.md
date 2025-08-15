//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.footer](index.md)/[PersistentFooter](-persistent-footer.md)

# PersistentFooter

[JVM]\

@Composable

fun [PersistentFooter](-persistent-footer.md)(modifier: Modifier = Modifier, primaryButton: @Composable() -&gt; Unit? = null, actionMode: [ActionMode](-action-mode/index.md) = ActionMode.RelatedActions, secondaryButton: @Composable() -&gt; Unit? = null, tertiaryButton: @Composable() -&gt; Unit? = null, overflowMenuButton: @Composable() -&gt; Unit? = null, helperText: @Composable() -&gt; Unit? = null, divider: @Composable() -&gt; Unit? = null, elevation: Dp = 3.dp, colors: [PersistentFooterColors](-persistent-footer-colors/index.md) = PersistentFooterDefaults.colors(), styles: [PersistentFooterStyles](-persistent-footer-styles/index.md) = PersistentFooterDefaults.styles())

The PersistentFooter is a footer that is designed to be placed at the bottom of the screen. The footer supports 1-3 actions on small devices and 1-4 actions on larger screens. The actions are described in order of significance: primary button, secondary button, tertiary button (on large screens only), and an overflow menu icon button. The primary button is usually constrained to be laid out at the end of the footer. The other buttons are optional. There is also an optional helper text that is only supported in [ActionMode.OpposingActions](-action-mode/-opposing-actions/index.md).

#### Parameters

JVM

| | |
|---|---|
| primaryButton | a composable to be displayed at the end of the footer |
| modifier | optional Modifier |
| actionMode | the [ActionMode](-action-mode/index.md) that determines how the PersistentFooter should be displayed |
| secondaryButton | an optional composable to be displayed along side of the primary button or on opposing side of the primary button, see [ActionMode](-action-mode/index.md) |
| tertiaryButton | an optional composable only supported on larger screens and [ActionMode.RelatedActions](-action-mode/-related-actions/index.md) |
| overflowMenuButton | an optional composable only supported in [ActionMode.RelatedActions](-action-mode/-related-actions/index.md) |
| helperText | an optional composable only supported in [ActionMode.OpposingActions](-action-mode/-opposing-actions/index.md) |
| divider | an optional composable to be used as the divider |
| elevation | optional elevation to apply to the footer, default is 0 |
| colors | colors to be applied to the PersistentFooter |
| styles | styles to be applied to the PersistentFooter |
