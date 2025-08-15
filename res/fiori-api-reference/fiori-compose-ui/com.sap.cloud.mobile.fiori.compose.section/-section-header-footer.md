//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.section](index.md)/[SectionHeaderFooter](-section-header-footer.md)

# SectionHeaderFooter

[JVM]\

@Composable

fun [SectionHeaderFooter](-section-header-footer.md)(modifier: Modifier = Modifier, text: String? = null, maxLines: Int = 3, buttonOne: @Composable() -&gt; Unit? = null, buttonTwo: @Composable() -&gt; Unit? = null, buttonOneAtStart: Boolean = false, buttonTwoAtStart: Boolean = false, styles: [SectionHeaderFooterStyles](-section-header-footer-styles/index.md) = SectionHeaderFooterDefaults.styles())

Composable function to display a section header or footer with optional buttons.

The [SectionHeaderFooterTestTags](-section-header-footer-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in this component. This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| modifier | Modifier to be applied to the layout. |
| text | Optional text to be displayed in the header or footer. |
| maxLines | Maximum number of lines for the text. Default is 3. |
| buttonOne | Optional composable function to display the first button. |
| buttonTwo | Optional composable function to display the second button. |
| buttonOneAtStart | Boolean flag to position the first button at the start. Default is false. |
| buttonTwoAtStart | Boolean flag to position the second button at the start. Default is false. |
| styles | Styles to be applied to the section header or footer. Default is provided by `SectionHeaderFooterDefaults.styles()`. |
