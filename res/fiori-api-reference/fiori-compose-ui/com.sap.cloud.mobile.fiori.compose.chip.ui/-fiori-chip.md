//[fiori-compose-ui](../../index.md)/[com.sap.cloud.mobile.fiori.compose.chip.ui](index.md)/[FioriChip](-fiori-chip.md)

# FioriChip

[JVM]\

@Composable

fun [FioriChip](-fiori-chip.md)(value: [FioriSingleSelectionChipValue](-fiori-single-selection-chip-value/index.md), onValueChange: ([FioriSingleSelectionChipValue](-fiori-single-selection-chip-value/index.md)) -&gt; Unit, modifier: Modifier = Modifier, singleRow: Boolean, enabled: Boolean = true, label: String? = null, helperText: String? = null, isError: Boolean = false, errorIcon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = FioriIcon(resId = R.drawable.ic_sap_icon_status_circle_outlined), errorMessage: String? = null, colors: [FioriChipColors](-fiori-chip-colors/index.md) = FioriChipDefaults.colors(), textStyles: [FioriChipTextStyles](-fiori-chip-text-styles/index.md) = FioriChipDefaults.textStyles(), styles: [FioriChipStyles](-fiori-chip-styles/index.md) = FioriChipDefaults.styles(), required: Boolean = false, inlineNoticeData: [InlineNoticeData](../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) = InlineNoticeData(), onHyperlinkClick: () -&gt; Unit? = null)

Fiori Chip.

FioriChip allow users to make a single selections from chips. The UI include label,multiples chips,error message

The [FioriChipTestTags](-fiori-chip-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriChip](-fiori-chip.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| value | The data to generate the FioriChip UI |
| onValueChange | The call back after user select,FioriSingleSelectionChipValue will be return |
| modifier | The modifier pass in |
| singleRow | Does all the chips displayed in one row |
| enabled | Enable the chips or not |
| label | The label text of chip cell |
| helperText | The label text of helper text under chips |
| isError | Does need to display error message or not |
| errorIcon | The icon for error message |
| errorMessage | The error message defined |
| colors | The colors defined in FioriChip Cell, it have default value, user can also customize it |
| textStyles | The textStyles defined in FioriChip Cell, it have default value, user can also customize it |
| styles | The styles including padding size defined in FioriChip Cell, it have default value, user can also customize it |
| required | a Boolean determines if the chip selection is mandatory, default is false. With true value, the label is followed by a character &quot;*&quot; |
| inlineNoticeData | InlineNoticeData that contains information about the inline notice to be displayed |
| onHyperlinkClick | a callback function that is invoked when the hyperlink in the inline notice is clicked |

[JVM]\

@Composable

fun [FioriChip](-fiori-chip.md)(value: [FioriMultiSelectionChipValue](-fiori-multi-selection-chip-value/index.md), onValueChange: ([FioriMultiSelectionChipValue](-fiori-multi-selection-chip-value/index.md)) -&gt; Unit, modifier: Modifier = Modifier, singleRow: Boolean, enabled: Boolean = true, label: String? = null, helperText: String? = null, isError: Boolean = false, errorIcon: [FioriIcon](../com.sap.cloud.mobile.fiori.compose.common/-fiori-icon/index.md)? = FioriIcon(resId = R.drawable.ic_sap_icon_status_circle_outlined), errorMessage: String? = null, colors: [FioriChipColors](-fiori-chip-colors/index.md) = FioriChipDefaults.colors(), textStyles: [FioriChipTextStyles](-fiori-chip-text-styles/index.md) = FioriChipDefaults.textStyles(), styles: [FioriChipStyles](-fiori-chip-styles/index.md) = FioriChipDefaults.styles(), required: Boolean = false, inlineNoticeData: [InlineNoticeData](../com.sap.cloud.mobile.fiori.compose.inlinenotice.model/-inline-notice-data/index.md) = InlineNoticeData(), onHyperlinkClick: () -&gt; Unit? = null)

Fiori Chip.

FioriChip allow users to make multiple selections from chips. The UI include label ,multiples chips, error message

The [FioriChipTestTags](-fiori-chip-test-tags/index.md) class serves as a comprehensive collection of test tags for the various components used in the [FioriChip](-fiori-chip.md). This class is particularly beneficial for automated testing, ensuring that each UI component is properly identified and tested in accordance with best practices.

#### Parameters

JVM

| | |
|---|---|
| value | The data to generate the FioriChip UI |
| onValueChange | The call back after user select,FioriMultiSelectionChipValue will be return |
| modifier | The modifier pass in |
| singleRow | Does all the chips displayed in one row |
| enabled | Enable the chips or not |
| label | The label text of chip cell |
| helperText | The label text of helper text under chips |
| isError | Does need to display error message or not |
| errorIcon | The icon for error message |
| errorMessage | The error message defined |
| colors | The colors defined in FioriChip Cell, it have default value, user can also customize it |
| textStyles | The textStyles defined in FioriChip Cell, it have default value, user can also customize it |
| styles | The styles including padding size defined in FioriChip Cell, it have default value, user can also customize it |
| required | a Boolean determines if the chip selection is mandatory, default is false. With true value, the label is followed by a character &quot;*&quot; |
| inlineNoticeData | InlineNoticeData that contains information about the inline notice to be displayed |
| onHyperlinkClick | a callback function that is invoked when the hyperlink in the inline notice is clicked |
