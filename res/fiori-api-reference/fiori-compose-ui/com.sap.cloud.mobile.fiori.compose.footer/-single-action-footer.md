//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.footer](index.md)/[SingleActionFooter](-single-action-footer.md)

# SingleActionFooter

[JVM]\

@Composable

fun [SingleActionFooter](-single-action-footer.md)(modifier: Modifier = Modifier, primaryButton: @Composable() -&gt; Unit? = null, divider: @Composable() -&gt; Unit? = null, elevation: Dp = 0.dp, colors: [PersistentFooterColors](-persistent-footer-colors/index.md) = PersistentFooterDefaults.colors(), styles: [PersistentFooterStyles](-persistent-footer-styles/index.md) = PersistentFooterDefaults.styles())

An out of the box footer that supports a single action, centered aligned in the footer. To use a single action at the end of the footer, or if multiple actions are needed use [RelatedActionsFooter](-related-actions-footer.md) or [OpposingActionsFooter](-opposing-actions-footer.md) instead.

#### Parameters

JVM

| | |
|---|---|
| primaryButton | a composable to be displayed at the end of the footer |
| modifier | optional Modifier |
| divider | an optional composable to be used as the divider |
| elevation | optional elevation to apply to the footer, default is 0 |
| colors | colors to be applied to the PersistentFooter |
| styles | styles to be applied to the PersistentFooter |
