//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.footer](index.md)/[RelatedActionsFooter](-related-actions-footer.md)

# RelatedActionsFooter

[JVM]\

@Composable

fun [RelatedActionsFooter](-related-actions-footer.md)(modifier: Modifier = Modifier, primaryButton: @Composable() -&gt; Unit? = null, secondaryButton: @Composable() -&gt; Unit? = null, tertiaryButton: @Composable() -&gt; Unit? = null, overflowMenuButton: @Composable() -&gt; Unit? = null, divider: @Composable() -&gt; Unit? = null, elevation: Dp = 0.dp, colors: [PersistentFooterColors](-persistent-footer-colors/index.md) = PersistentFooterDefaults.colors(), styles: [PersistentFooterStyles](-persistent-footer-styles/index.md) = PersistentFooterDefaults.styles())

An out of the box footer that supports a set of related actions. The buttons are all grouped together towards the end of the footer with the exception that the overflow menu button is placed at the start of the footer on smaller screens.

#### Parameters

JVM

| | |
|---|---|
| primaryButton | a composable to be displayed at the end of the footer |
| modifier | optional Modifier |
| secondaryButton | an optional composable to be displayed along side of the primary button |
| tertiaryButton | an optional composable only supported on larger screens, it is placed |
| overflowMenuButton | an optional composable placed along side of the rest of the buttons in larger screen sizes, or at the start of the footer in smaller screen sizes |
| divider | an optional composable to be used as the divider |
| elevation | optional elevation to apply to the footer, default is 0 |
| colors | colors to be applied to the PersistentFooter |
| styles | styles to be applied to the PersistentFooter |
